import json
import os
import tempfile
import unittest

from pulsemeeter.settings import read_language, SYSTEM_LANGUAGE


class ReadLanguageTest(unittest.TestCase):

    def write_config(self, content):
        handle, path = tempfile.mkstemp(suffix='.json')
        with os.fdopen(handle, 'w', encoding='utf-8') as file:
            file.write(content)
        self.addCleanup(os.remove, path)
        return path

    def test_reads_stored_language(self):
        path = self.write_config(json.dumps({'language': 'en'}))
        assert read_language(path) == 'en'

    def test_missing_key_uses_system(self):
        path = self.write_config(json.dumps({'layout': 'Blocks'}))
        assert read_language(path) == SYSTEM_LANGUAGE

    def test_unknown_language_uses_system(self):
        path = self.write_config(json.dumps({'language': 'klingon'}))
        assert read_language(path) == SYSTEM_LANGUAGE

    def test_missing_file_uses_system(self):
        assert read_language('/nonexistent/config.json') == SYSTEM_LANGUAGE

    def test_broken_file_uses_system(self):
        path = self.write_config('{not json')
        assert read_language(path) == SYSTEM_LANGUAGE

    def test_non_object_json_uses_system(self):
        path = self.write_config('[1, 2, 3]')
        assert read_language(path) == SYSTEM_LANGUAGE
