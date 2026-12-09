import logging

# pylint: disable=wrong-import-order,wrong-import-position
import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Gdk', '4.0')
from gi.repository import Gtk, Gdk  # noqa: E402
# pylint: enable=wrong-import-order,wrong-import-position

LOG = logging.getLogger("generic")

DEFAULT_THEME = 'System'

DARK_RELIC_CSS = '''
@define-color relic_bg #0a0d14;
@define-color relic_panel #111723;
@define-color relic_card #0d121c;
@define-color relic_line #232c3d;
@define-color relic_control_line #2f3a50;
@define-color relic_gold #d4af5a;
@define-color relic_gold_dim #6b5a2e;
@define-color relic_cyan #49c6dc;
@define-color relic_cyan_bg #123540;
@define-color relic_cyan_text #8fe6f5;
@define-color relic_red #a8484e;
@define-color relic_red_bg #3a1518;
@define-color relic_red_text #f0a3a7;
@define-color relic_text #e8e2d0;
@define-color relic_title #f0e6c8;
@define-color relic_muted #7f889b;

window.pulsemeeter {
    background-color: @relic_bg;
    color: @relic_text;
}

window.pulsemeeter label {
    color: @relic_text;
}

window.pulsemeeter label.dim-label,
window.pulsemeeter label:disabled {
    color: @relic_muted;
}

window.pulsemeeter frame {
    background-color: @relic_panel;
    border: 1px solid @relic_gold_dim;
    border-radius: 6px;
}

window.pulsemeeter frame:not(.device-frame):not(.app-frame) > box > label {
    color: @relic_gold;
    letter-spacing: 1px;
}

window.pulsemeeter frame.device-frame,
window.pulsemeeter frame.app-frame {
    background-color: @relic_card;
    border: 1px solid @relic_line;
    border-radius: 5px;
    padding: 6px 8px;
}

window.pulsemeeter frame.device-frame label,
window.pulsemeeter frame.app-frame label {
    color: @relic_title;
}

window.pulsemeeter frame.device-frame label:disabled,
window.pulsemeeter frame.app-frame label:disabled {
    color: @relic_muted;
}

window.pulsemeeter button {
    background-color: @relic_card;
    background-image: none;
    color: #c9cfdb;
    border: 1px solid @relic_control_line;
    border-radius: 4px;
    box-shadow: none;
    text-shadow: none;
}

window.pulsemeeter button:hover {
    background-color: #16202e;
    border-color: @relic_gold;
}

window.pulsemeeter button:active,
window.pulsemeeter button:checked {
    background-color: @relic_cyan_bg;
    border-color: @relic_cyan;
    color: @relic_cyan_text;
}

window.pulsemeeter button:checked label {
    color: @relic_cyan_text;
}

window.pulsemeeter button.mute-button:checked {
    background-color: @relic_red_bg;
    border-color: @relic_red;
    color: @relic_red_text;
}

window.pulsemeeter button.header-button,
window.pulsemeeter menubutton.header-button > button,
window.pulsemeeter menubutton.add-button > button {
    color: @relic_gold;
    border-color: @relic_gold_dim;
}

window.pulsemeeter menubutton.add-button > button:hover {
    border-color: @relic_gold;
    background-color: #16202e;
}

window.pulsemeeter button.mute-button label,
window.pulsemeeter frame button.mute-button label,
window.pulsemeeter button.primary-button label,
window.pulsemeeter frame button.primary-button label {
    color: #9aa3b5;
    font-size: 11px;
}

window.pulsemeeter button.mute-button,
window.pulsemeeter button.primary-button {
    padding: 2px 8px;
    min-height: 0;
    margin-top: 6px;
    margin-left: 8px;
}

window.pulsemeeter frame button.mute-button:checked label {
    color: @relic_red_text;
}

window.pulsemeeter frame button.primary-button:checked label {
    color: @relic_cyan_text;
}

window.pulsemeeter dropdown > button,
window.pulsemeeter frame dropdown > button {
    color: @relic_gold;
    border-color: @relic_gold_dim;
    background-color: @relic_card;
}

window.pulsemeeter dropdown > button:hover,
window.pulsemeeter frame dropdown > button:hover {
    border-color: @relic_gold;
}

window.pulsemeeter dropdown > button label,
window.pulsemeeter frame.app-frame dropdown > button label,
window.pulsemeeter frame.device-frame dropdown > button label {
    color: @relic_gold;
}

window.pulsemeeter dropdown > button arrow,
window.pulsemeeter dropdown > button image {
    color: @relic_gold;
}

window.pulsemeeter popover row label,
window.pulsemeeter frame popover row label {
    color: @relic_text;
}

window.pulsemeeter button:disabled {
    color: @relic_muted;
    border-color: @relic_line;
}

window.pulsemeeter scale trough {
    background-color: @relic_line;
    border: none;
    border-radius: 2px;
    min-height: 4px;
    min-width: 4px;
}

window.pulsemeeter scale highlight {
    background-color: @relic_cyan;
    border: none;
    border-radius: 2px;
}

window.pulsemeeter scale slider {
    background-color: @relic_text;
    background-image: none;
    border: 2px solid @relic_cyan;
    border-radius: 50%;
    box-shadow: none;
    min-width: 10px;
    min-height: 10px;
    margin: -5px;
}

window.pulsemeeter scale slider:hover,
window.pulsemeeter scale slider:active {
    border-color: @relic_gold;
}

window.pulsemeeter scale value {
    color: #9aa3b5;
}

window.pulsemeeter progressbar trough {
    background-color: #1a2130;
    border: none;
    border-radius: 2px;
}

window.pulsemeeter progressbar progress {
    background-color: @relic_gold;
    background-image: none;
    border: none;
    border-radius: 2px;
}

window.pulsemeeter entry,
window.pulsemeeter spinbutton {
    background-color: @relic_card;
    color: @relic_text;
    border: 1px solid @relic_control_line;
    box-shadow: none;
}

window.pulsemeeter entry:focus-within,
window.pulsemeeter spinbutton:focus-within {
    border-color: @relic_cyan;
}

window.pulsemeeter checkbutton check,
window.pulsemeeter checkbutton radio {
    background-color: @relic_card;
    background-image: none;
    border: 1px solid @relic_control_line;
    color: @relic_bg;
}

window.pulsemeeter checkbutton check:checked,
window.pulsemeeter checkbutton radio:checked {
    background-color: @relic_cyan;
    border-color: @relic_cyan;
}

window.pulsemeeter switch {
    background-color: @relic_line;
    border: 1px solid @relic_control_line;
}

window.pulsemeeter switch:checked {
    background-color: @relic_cyan;
}

window.pulsemeeter switch > slider {
    background-color: @relic_text;
    background-image: none;
    box-shadow: none;
}

window.pulsemeeter popover > contents {
    background-color: @relic_panel;
    color: @relic_text;
    border: 1px solid @relic_gold_dim;
    box-shadow: none;
}

window.pulsemeeter popover > arrow {
    background-color: @relic_panel;
    border-color: @relic_gold_dim;
}

window.pulsemeeter popover row:hover {
    background-color: #16202e;
}

window.pulsemeeter popover row:selected {
    background-color: @relic_cyan_bg;
    color: @relic_cyan_text;
}

window.pulsemeeter stackswitcher > button:checked {
    border-color: @relic_gold;
    color: @relic_gold;
    background-color: @relic_panel;
}

window.pulsemeeter scrollbar {
    background-color: transparent;
}

window.pulsemeeter scrollbar slider {
    background-color: @relic_control_line;
}

window.pulsemeeter *:focus-visible {
    outline-color: @relic_cyan;
}
'''

THEMES = {
    DEFAULT_THEME: None,
    'Dark Relic': DARK_RELIC_CSS,
}

DARK_THEMES = {'Dark Relic'}

LABELED_THEMES = {'Dark Relic'}

_state = {'provider': None, 'prefer_dark': None, 'name': DEFAULT_THEME}


def get_theme_list() -> list[str]:
    return list(THEMES)


def show_button_labels() -> bool:
    return _state['name'] in LABELED_THEMES


def toggle_child(icon_name: str, text: str) -> Gtk.Widget:
    if show_button_labels():
        return Gtk.Label(label=text)
    return Gtk.Image.new_from_icon_name(icon_name)


def apply_theme(name: str):
    display = Gdk.Display.get_default()
    settings = Gtk.Settings.get_default()
    if display is None or settings is None:
        return

    if name not in THEMES:
        LOG.warning('Unknown theme %s, using %s', name, DEFAULT_THEME)
        name = DEFAULT_THEME

    _state['name'] = name

    if _state['provider'] is not None:
        Gtk.StyleContext.remove_provider_for_display(display, _state['provider'])
        _state['provider'] = None

    if _state['prefer_dark'] is None:
        _state['prefer_dark'] = settings.get_property('gtk-application-prefer-dark-theme')

    if name in DARK_THEMES:
        settings.set_property('gtk-application-prefer-dark-theme', True)
    else:
        settings.set_property('gtk-application-prefer-dark-theme', _state['prefer_dark'])

    css = THEMES[name]
    if css is None:
        return

    provider = Gtk.CssProvider()
    if hasattr(provider, 'load_from_string'):
        provider.load_from_string(css)
    else:
        provider.load_from_data(css.encode())
    Gtk.StyleContext.add_provider_for_display(display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    _state['provider'] = provider
