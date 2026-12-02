import io
import json

import pytest
import app as module


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-placeholder')
    monkeypatch.setenv('STUDYFLOW_ACCESS_CODE', 'test-code')
    return module.create_app().test_client()


HEADERS = {'X-Access-Code': 'test-code'}


def test_json_mode_request(monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'test-placeholder')
    def fake_open(req, timeout):
        body = json.loads(req.data)
        assert body['text']['format']['type'] == 'json_object'
        assert 'json' in body['input'].lower()
        response = {'status': 'completed', 'output': [{'content': [
            {'type': 'output_text', 'text': '{"text":"Example"}'}
        ]}]}
        return io.BytesIO(json.dumps(response).encode())
    monkeypatch.setattr(module, 'urlopen', fake_open)
    assert module.generate_ai({'tool': 'summary', 'source': 'Python'}) == {'text': 'Example'}


def test_index_and_health(client):
    assert b'StudyFlow' in client.get('/').data
    assert client.get('/health').json == {'status': 'ok'}


def test_access_required(client):
    assert client.post('/api/generate', json={}).status_code == 401


def test_missing_configuration(client, monkeypatch):
    monkeypatch.delenv('OPENAI_API_KEY')
    assert client.post('/api/generate', json={}, headers=HEADERS).status_code == 503


@pytest.mark.parametrize('payload', [{}, {'tool':'bad','source':'text'}, {'tool':'summary','source':' '}, {'tool':'summary','source':'x'*24001}, {'tool':'quiz','source':'text','count':20}])
def test_invalid_input(client, payload):
    assert client.post('/api/generate', json=payload, headers=HEADERS).status_code == 400


def test_txt(client):
    r = client.post('/api/extract', data={'file':(io.BytesIO('Hej världen'.encode()),'notes.txt')})
    assert r.json == {'text':'Hej världen'}


def test_bad_pdf(client):
    assert client.post('/api/extract', data={'file':(io.BytesIO(b'invalid'),'bad.pdf')}).status_code == 400


def test_unsupported_upload(client):
    assert client.post('/api/extract', data={'file':(io.BytesIO(b'hello'),'test.exe')}).status_code == 400


def test_summary(client, monkeypatch):
    monkeypatch.setattr(module, 'generate_ai', lambda payload: {'text':'Example summary'})
    r = client.post('/api/generate', json={'tool':'summary','source':'Test source'}, headers=HEADERS)
    assert r.status_code == 200 and r.json['result']['text'] == 'Example summary'


def test_topic_mode(client, monkeypatch):
    def fake(payload):
        assert payload['mode'] == 'AI Knowledge'
        return {'text':'Example'}
    monkeypatch.setattr(module, 'generate_ai', fake)
    assert client.post('/api/generate', json={'tool':'explanation','source':'Python','kind':'topic','mode':'Source Only'}, headers=HEADERS).status_code == 200


def test_bad_ai_result(client, monkeypatch):
    monkeypatch.setattr(module,'generate_ai',lambda payload:{'questions':[{'question':'Q','options':['A','B'],'answer':8,'explanation':'E'}]})
    assert client.post('/api/generate',json={'tool':'quiz','source':'Test'},headers=HEADERS).status_code==502


def test_quiz_and_flashcards(client, monkeypatch):
    for tool, data in [('quiz',{'questions':[{'question':'Q','options':['A','B'],'answer':1,'explanation':'E'}]}),('flashcards',{'cards':[{'front':'Q','back':'A'}]})]:
        monkeypatch.setattr(module,'generate_ai',lambda payload:data)
        assert client.post('/api/generate',json={'tool':tool,'source':'Test'},headers=HEADERS).json['result']==data


def test_rate_limit(client, monkeypatch):
    monkeypatch.setattr(module,'generate_ai',lambda payload:{'text':'Example'})
    for _ in range(5):
        assert client.post('/api/generate',json={'tool':'summary','source':'Test'},headers=HEADERS).status_code==200
    assert client.post('/api/generate',json={'tool':'summary','source':'Test'},headers=HEADERS).status_code==429
