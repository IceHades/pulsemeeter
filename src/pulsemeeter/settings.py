'''
Settings for the runtime of pulsemeeter
'''
import gettext
import json
import os


VERSION = '2.2.0'
APP_NAME = "pulsemeeter"

# config settings
HOME = os.getenv('HOME', os.getenv('USERPROFILE'))
XDG_CONFIG_HOME = os.getenv('XDG_CONFIG_HOME', os.path.join(HOME, '.config'))
XDG_DATA_HOME = os.getenv('XDG_DATA_HOME', os.path.join(HOME, '.local/share'))
XDG_STATE_HOME = os.getenv('XDG_STATE_HOME', os.path.join(HOME, '.local/state'))
APP_RUNTIME_DIR = os.path.dirname(__file__)
CONFIG_DIR = os.path.join(XDG_CONFIG_HOME, 'pulsemeeter')
CONFIG_FILE = os.path.join(CONFIG_DIR, 'config.json')
LOG_DIR = os.path.join(XDG_STATE_HOME, 'pulsemeeter')
LOG_FILE = os.path.join(LOG_DIR, 'pulsemeeter.log')


# logging
DEBUG = False

SYSTEM_LANGUAGE = 'system'
LANGUAGES = {
    SYSTEM_LANGUAGE: 'System',
    'en': 'English',
    'de_DE': 'Deutsch',
    'es': 'Español',
    'et': 'Eesti',
    'pt_BR': 'Português (Brasil)',
}


def read_language(config_file):
    try:
        with open(config_file, encoding='utf-8') as file:
            language = json.load(file).get('language', SYSTEM_LANGUAGE)
    except (OSError, ValueError, AttributeError):
        return SYSTEM_LANGUAGE
    return language if language in LANGUAGES else SYSTEM_LANGUAGE


LANGUAGE = read_language(CONFIG_FILE)
if LANGUAGE != SYSTEM_LANGUAGE:
    os.environ['LANGUAGE'] = LANGUAGE

# Translations
LOCALE_DIR = ''
LOCALE_DIRS = [
    '/usr/share/locale',
    '/usr/local/share/locale',
    os.path.join(APP_RUNTIME_DIR, "locale"),
    os.path.join(XDG_DATA_HOME, "locale")
]

# Search for translations
for locale_dir in LOCALE_DIRS:
    try:
        gettext.translation(APP_NAME, locale_dir)  # look for .mo files in path
        LOCALE_DIR = locale_dir  # set it when no exception is raised

    # ignore when we dont find it
    except FileNotFoundError:
        pass

gettext.bindtextdomain(APP_NAME, LOCALE_DIR)
gettext.textdomain(APP_NAME)
