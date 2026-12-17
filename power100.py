# -*- coding: utf-8 -*-
"""Windowsin virrankäyttösuunnitelmien hallintaohjelma."""

from __future__ import annotations

import argparse
import hashlib
import re
import ctypes
import subprocess
import sys
import tempfile
import tkinter as tk
import uuid
from dataclasses import dataclass
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk


class Texts:
    @staticmethod
    def _finnish_texts() -> dict[str, str]:
        return {
            "window_title": "Windowsin virrankäyttösuunnitelmat",
            "language": "Kieli",
            "plan": "Virrankäyttösuunnitelma",
            "refresh": "Päivitä",
            "activate": "Ota käyttöön",
            "import_pow": "Tuo .pow",
            "export_pow": "Vie .pow",
            "restart_admin": "Käynnistä järjestelmänvalvojana",
            "add_plan": "Lisää suunnitelma",
            "delete_plan": "Poista suunnitelma",
            "open_pow": "Avaa .pow muokattavaksi",
            "save_pow_as": "Tallenna .pow uutena",
            "close_pow": "Sulje .pow",
            "no_open_pow_status": "Ei avointa .pow-tiedostoa.",
            "settings": "Suunnitelman asetukset",
            "setting": "Asetus",
            "ac_column": "Verkkovirta (aika/arvo)",
            "dc_column": "Akku (aika/arvo)",
            "setting_guid": "Asetuksen GUID",
            "ac_value": "Verkkovirran arvo",
            "dc_value": "Akun arvo",
            "save_values": "Tallenna arvot",
            "edit_help": (
                "Avaa aikavalinta kaksoisnapsauttamalla aika-arvoa. "
                "Vahvistetut muutokset tallentuvat automaattisesti."
            ),
            "ready": "Valmis",
            "active_marker": " (käytössä)",
            "unnamed_plan": "Nimetön suunnitelma",
            "other_group": "Muut",
            "unnamed_setting": "Nimetön asetus",
            "powercfg_start_error": "powercfg-ohjelmaa ei voitu käynnistää: {error}",
            "powercfg_decode_error": "powercfg-tulosteen koodisivua {code_page} ei voitu tulkita: {error}",
            "powercfg_exit_error": "powercfg päättyi virhekoodiin {code}",
            "no_plans": "powercfg ei palauttanut virrankäyttösuunnitelmia.",
            "read_plans_error": "Suunnitelmien lukeminen epäonnistui",
            "no_settings": "Suunnitelmasta ei saatu luettavia asetuksia.",
            "read_settings_error": "Asetusten lukeminen epäonnistui",
            "settings_loaded": "Ladattiin {count} asetusta suunnitelmalle {name}.",
            "time": "Aika",
            "invalid_value": "Virheellinen arvo",
            "edit_time": "Muokkaa aikaa",
            "ac": "Verkkovirta",
            "dc": "Akku",
            "hours": "Tunnit",
            "minutes": "Minuutit",
            "seconds": "Sekunnit",
            "invalid_time": "Virheellinen aika",
            "ok": "OK",
            "cancel": "Peruuta",
            "pow_not_found": "Avattua .pow-tiedostoa ei löydy.",
            "empty_pow": "powercfg tuotti tyhjän .pow-tiedoston.",
            "pow_changed": (
                "Alkuperäinen tiedosto on muuttunut avaamisen jälkeen. "
                "Sitä ei korvattu; tallenna muutokset uutena tiedostona."
            ),
            "pow_save_error": ".pow-tiedoston tallennus epäonnistui: {error}",
            "value_format_error": (
                "{label} on annettava muodossa HH:MM:SS, sekunteina, desimaalina "
                "tai 0x-alkuisena heksalukuna."
            ),
            "value_range_error": "{label} on oltava välillä 0–0xFFFFFFFF.",
            "select_setting": "Valitse asetus",
            "select_setting_to_save": "Valitse virrankäyttöasetus ennen arvojen tallentamista.",
            "active_plan_unverified": "Aktiivista suunnitelmaa ei voitu varmistaa.",
            "edited_plan_missing": "Muokattua suunnitelmaa ei enää löydy Windowsista.",
            "saved_setting_unverified": "Tallennettua asetusta ei voitu tarkistaa Windowsista.",
            "values_not_preserved": (
                "Windows ei säilyttänyt pyydettyjä arvoja. "
                "Verkkovirta: pyydetty {ac}, tallennettu {actual_ac}; "
                "akku: pyydetty {dc}, tallennettu {actual_dc}."
            ),
            "pow_saved": "Muutokset tallennettiin tiedostoon {path}.",
            "active_values_saved": "Arvot päivitettiin käytössä olevaan suunnitelmaan {name}.",
            "inactive_values_saved": (
                "Arvot tallennettiin suunnitelmaan {name}, "
                "joka ei ole käytössä. Ota se käyttöön, jotta se vaikuttaa järjestelmään."
            ),
            "pow_save_incomplete": (
                "{error}\n\n.pow-tiedostoa ei päivitetty. Tilapäisessä suunnitelmassa "
                "voi olla tallentamattomia muutoksia; yritä tallennusta uudelleen."
            ),
            "save_partially_failed": (
                "{error}\n\nAsetuksen arvo on voinut muuttua osittain. "
                "Päivitä suunnitelman asetukset ennen uutta yritystä."
            ),
            "save_requires_admin": "Tallennus vaatii järjestelmänvalvojan oikeudet",
            "retry_as_admin": (
                "{error}\n\nKäynnistetäänkö ohjelma uudelleen "
                "järjestelmänvalvojana ja yritetäänkö tallennusta uudelleen?"
            ),
            "save_setting_error": "Asetuksen tallentaminen epäonnistui",
            "restore_edit_error": "Muokkausta ei voitu palauttaa",
            "selected_setting_missing": "Valittua asetusta ei löytynyt suunnitelmasta.",
            "launch_error": "Ohjelman käynnistys epäonnistui",
            "admin_launch_error": "Järjestelmänvalvojana käynnistämisen virhekoodi: {code}",
            "temporary_plan": "Tilapäinen suunnitelma",
            "cannot_activate_temporary": (
                "Tiedoston muokkausta varten avattua tilapäistä suunnitelmaa "
                "ei voi ottaa käyttöön."
            ),
            "activate_error": "Suunnitelman käyttöönotto epäonnistui",
            "activated": "Otettiin käyttöön: {name}.",
            "select_plan": "Valitse suunnitelma",
            "select_plan_to_copy": "Valitse ensin suunnitelma uuden suunnitelman pohjaksi.",
            "add_plan_prompt": (
                "Uusi suunnitelma kopioidaan suunnitelmasta {name}.\n"
                "Anna uuden suunnitelman nimi:"
            ),
            "plan_copy_name": "{name} kopio",
            "invalid_name": "Virheellinen nimi",
            "invalid_plan_name": "Anna suunnitelmalle yksirivinen, ei-tyhjä nimi.",
            "add_requires_admin": "{error}\n\nLisääminen voi vaatia järjestelmänvalvojan oikeudet.",
            "add_plan_error": "Suunnitelman lisääminen epäonnistui",
            "rename_plan_error": "Suunnitelman nimeäminen epäonnistui",
            "rename_plan_failed": "{error}\n\nKopio luotiin, mutta sitä ei nimetty. Sen GUID on {guid}.",
            "new_plan_missing_title": "Uutta suunnitelmaa ei löytynyt",
            "new_plan_missing": "Suunnitelma luotiin, mutta ei näy luettelossa. GUID: {guid}",
            "plan_added": "Suunnitelma {name} lisättiin; sitä ei otettu käyttöön.",
            "selected_plan_missing": "Valittua suunnitelmaa ei enää löydy Windowsista.",
            "cannot_delete_active": (
                "Käytössä olevaa suunnitelmaa ei voi poistaa. "
                "Ota ensin toinen suunnitelma käyttöön."
            ),
            "cannot_delete_temporary": (
                "Avatun .pow-tiedoston tilapäistä suunnitelmaa ei voi poistaa tästä. "
                "Käytä Sulje .pow -painiketta."
            ),
            "select_plan_to_delete": "Valitse ensin poistettava suunnitelma.",
            "cannot_delete_plan": "Suunnitelmaa ei voi poistaa",
            "delete_plan_prompt": (
                "Poistetaanko Windowsista suunnitelma:\n\n{name}\n{guid}\n\n"
                "Poistoa ei voi perua. .pow-tiedostoja ei poisteta."
            ),
            "delete_requires_admin": "{error}\n\nPoistaminen voi vaatia järjestelmänvalvojan oikeudet.",
            "delete_plan_error": "Suunnitelman poistaminen epäonnistui",
            "plan_deleted": "Suunnitelma {name} poistettiin.",
            "file_already_open": "Tiedosto on jo auki",
            "close_existing_pow": "Sulje nykyinen .pow-tiedosto ennen uuden avaamista.",
            "admin_required": "Järjestelmänvalvojan oikeudet tarvitaan",
            "open_requires_admin": (
                "Tiedoston muokkaus vaatii järjestelmänvalvojan oikeudet. "
                "Käynnistetäänkö ohjelma uudelleen järjestelmänvalvojana?"
            ),
            "power_plan_files": "Virrankäyttösuunnitelmat",
            "all_files": "Kaikki tiedostot",
            "open_file_error": "Tiedoston avaaminen epäonnistui",
            "editing_pow": (
                "Muokataan: {path} (tilapäinen suunnitelma {guid}). "
                "Muutokset tallennetaan automaattisesti alkuperäiseen tiedostoon."
            ),
            "temporary_plan_missing_title": "Tilapäistä suunnitelmaa ei löytynyt",
            "temporary_plan_missing": (
                "Tuotu suunnitelma {guid} ei näy luettelossa. "
                "Yritä päivittää luettelo tai sulje .pow."
            ),
            "no_open_file": "Ei avointa tiedostoa",
            "open_file_first": "Avaa ensin .pow-tiedosto.",
            "select_temporary_plan": "Valitse tilapäinen suunnitelma",
            "select_temporary_plan_prompt": (
                "Valitse avatun .pow-tiedoston tilapäinen suunnitelma ja "
                "tallenna ensin muokatut arvot."
            ),
            "edit_in_progress": "Muokkaus on kesken",
            "confirm_inline_edit": "Vahvista ensin taulukon arvo Enterillä ja paina Tallenna arvot.",
            "save_failed": "Tallennus epäonnistui",
            "save_dirty_pow_prompt": (
                "Tallennetaanko tilapäisen suunnitelman nykyinen sisältö uuteen "
                "tiedostoon? Muokkauskentässä näkyvät arvot eivät välttämättä "
                "ole mukana."
            ),
            "unsaved_values": "Tallentamattomia arvoja",
            "confirm_edited_values": "Vahvista ensin muokatut arvot Enterillä.",
            "save_edited_pow_as": "Tallenna muokattu .pow uutena",
            "file_not_saved": "Tiedostoa ei tallennettu",
            "choose_new_filename": "Valitse uusi tiedostonimi. Olemassa olevia tiedostoja ei korvata.",
            "save_file_error": "Tiedoston tallentaminen epäonnistui",
            "edited_plan_saved": "Muokattu suunnitelma tallennettiin: {path}",
            "file_saved_title": "Tiedosto tallennettu",
            "file_saved": "Tallennettiin: {path}",
            "close_dirty_pow_prompt": (
                "Tilapäisessä suunnitelmassa voi olla tallentamattomia muutoksia. "
                "Sulkeminen poistaa ne. Suljetaanko tiedosto?"
            ),
            "close_pow_prompt": (
                "Tilapäinen suunnitelma poistetaan Windowsista. Suljetaanko tiedosto?"
            ),
            "plan_status_unverified": "Virrankäyttösuunnitelmien tilaa ei voitu tarkistaa.",
            "temporary_plan_active": (
                "Tilapäinen suunnitelma on käytössä. Ota toinen suunnitelma "
                "käyttöön ennen sulkemista."
            ),
            "delete_temporary_error": "Tilapäisen suunnitelman poistaminen epäonnistui",
            "temporary_guid_error": "{error}\nTilapäisen suunnitelman GUID: {guid}",
            "import_plan": "Tuo virrankäyttösuunnitelma",
            "import_plan_error": "Suunnitelman tuonti epäonnistui",
            "imported": "Tuotiin {name}.",
            "export_requires_admin_prompt": (
                "Virrankäyttösuunnitelman vienti vaatii järjestelmänvalvojan "
                "oikeudet. Käynnistetäänkö ohjelma uudelleen järjestelmänvalvojana?"
            ),
            "export_plan": "Vie virrankäyttösuunnitelma",
            "export_requires_admin": "Vienti vaatii järjestelmänvalvojan oikeudet",
            "retry_admin_message": "{error}\n\nKäynnistä ohjelma järjestelmänvalvojana ja yritä uudelleen.",
            "export_plan_error": "Suunnitelman vienti epäonnistui",
            "exported": "Vietiin {name} tiedostoon {path}.",
            "windows_only": "Tämä virrankäyttösuunnitelmien hallintaohjelma on Windowsille.",
        }

    @staticmethod
    def _english_texts() -> dict[str, str]:
        return {
            "window_title": "Windows power plans",
            "language": "Language",
            "plan": "Power plan",
            "refresh": "Refresh",
            "activate": "Activate",
            "import_pow": "Import .pow",
            "export_pow": "Export .pow",
            "restart_admin": "Restart as administrator",
            "add_plan": "Add plan",
            "delete_plan": "Delete plan",
            "open_pow": "Open .pow for editing",
            "save_pow_as": "Save .pow as",
            "close_pow": "Close .pow",
            "no_open_pow_status": "No .pow file open.",
            "settings": "Plan settings",
            "setting": "Setting",
            "ac_column": "Plugged in (time/value)",
            "dc_column": "On battery (time/value)",
            "setting_guid": "Setting GUID",
            "ac_value": "Plugged-in value",
            "dc_value": "Battery value",
            "save_values": "Save values",
            "edit_help": (
                "Double-click a time value to open the time selector. "
                "Confirmed changes are saved automatically."
            ),
            "ready": "Ready",
            "active_marker": " (active)",
            "unnamed_plan": "Unnamed plan",
            "other_group": "Other",
            "unnamed_setting": "Unnamed setting",
            "powercfg_start_error": "Could not start powercfg: {error}",
            "powercfg_decode_error": "Could not decode powercfg output using code page {code_page}: {error}",
            "powercfg_exit_error": "powercfg exited with code {code}",
            "no_plans": "powercfg returned no power plans.",
            "read_plans_error": "Failed to read power plans",
            "no_settings": "No readable settings were returned for the plan.",
            "read_settings_error": "Failed to read settings",
            "settings_loaded": "Loaded {count} settings for plan {name}.",
            "time": "Time",
            "invalid_value": "Invalid value",
            "edit_time": "Edit time",
            "ac": "Plugged in",
            "dc": "On battery",
            "hours": "Hours",
            "minutes": "Minutes",
            "seconds": "Seconds",
            "invalid_time": "Invalid time",
            "ok": "OK",
            "cancel": "Cancel",
            "pow_not_found": "The open .pow file could not be found.",
            "empty_pow": "powercfg produced an empty .pow file.",
            "pow_changed": (
                "The original file has changed since it was opened. "
                "It was not overwritten; save the changes as a new file."
            ),
            "pow_save_error": "Failed to save the .pow file: {error}",
            "value_format_error": (
                "{label} must be in HH:MM:SS format, seconds, decimal "
                "or hexadecimal starting with 0x."
            ),
            "value_range_error": "{label} must be between 0 and 0xFFFFFFFF.",
            "select_setting": "Select a setting",
            "select_setting_to_save": "Select a power setting before saving values.",
            "active_plan_unverified": "Could not verify the active plan.",
            "edited_plan_missing": "The edited plan no longer exists in Windows.",
            "saved_setting_unverified": "Could not verify the saved setting in Windows.",
            "values_not_preserved": (
                "Windows did not retain the requested values. "
                "Plugged in: requested {ac}, saved {actual_ac}; "
                "battery: requested {dc}, saved {actual_dc}."
            ),
            "pow_saved": "Changes saved to {path}.",
            "active_values_saved": "Values updated in the active plan {name}.",
            "inactive_values_saved": (
                "Values saved to plan {name}, which is not active. "
                "Activate it for the changes to affect the system."
            ),
            "pow_save_incomplete": (
                "{error}\n\nThe .pow file was not updated. The temporary plan "
                "may contain unsaved changes; try saving again."
            ),
            "save_partially_failed": (
                "{error}\n\nThe setting may have changed partially. "
                "Refresh the plan settings before trying again."
            ),
            "save_requires_admin": "Saving requires administrator rights",
            "retry_as_admin": (
                "{error}\n\nRestart the application as administrator "
                "and retry saving?"
            ),
            "save_setting_error": "Failed to save the setting",
            "restore_edit_error": "Could not restore the edit",
            "selected_setting_missing": "The selected setting was not found in the plan.",
            "launch_error": "Failed to start the application",
            "admin_launch_error": "Administrator launch error code: {code}",
            "temporary_plan": "Temporary plan",
            "cannot_activate_temporary": "The temporary plan opened for file editing cannot be activated.",
            "activate_error": "Failed to activate the plan",
            "activated": "Activated: {name}.",
            "select_plan": "Select a plan",
            "select_plan_to_copy": "First select a plan to use as the basis for the new plan.",
            "add_plan_prompt": "The new plan will be copied from {name}.\nEnter a name for the new plan:",
            "plan_copy_name": "{name} copy",
            "invalid_name": "Invalid name",
            "invalid_plan_name": "Enter a nonempty, single-line plan name.",
            "add_requires_admin": "{error}\n\nAdding a plan may require administrator rights.",
            "add_plan_error": "Failed to add the plan",
            "rename_plan_error": "Failed to name the plan",
            "rename_plan_failed": "{error}\n\nThe copy was created but not named. Its GUID is {guid}.",
            "new_plan_missing_title": "New plan not found",
            "new_plan_missing": "The plan was created but is not listed. GUID: {guid}",
            "plan_added": "Plan {name} was added; it was not activated.",
            "selected_plan_missing": "The selected plan no longer exists in Windows.",
            "cannot_delete_active": "The active plan cannot be deleted. Activate another plan first.",
            "cannot_delete_temporary": (
                "The temporary plan for an open .pow file cannot be deleted here. "
                "Use the Close .pow button."
            ),
            "select_plan_to_delete": "First select the plan to delete.",
            "cannot_delete_plan": "Cannot delete the plan",
            "delete_plan_prompt": (
                "Delete this plan from Windows?\n\n{name}\n{guid}\n\n"
                "This cannot be undone. .pow files will not be deleted."
            ),
            "delete_requires_admin": "{error}\n\nDeleting a plan may require administrator rights.",
            "delete_plan_error": "Failed to delete the plan",
            "plan_deleted": "Plan {name} deleted.",
            "file_already_open": "File already open",
            "close_existing_pow": "Close the current .pow file before opening another.",
            "admin_required": "Administrator rights required",
            "open_requires_admin": (
                "Editing the file requires administrator rights. "
                "Restart the application as administrator?"
            ),
            "power_plan_files": "Power plans",
            "all_files": "All files",
            "open_file_error": "Failed to open the file",
            "editing_pow": (
                "Editing: {path} (temporary plan {guid}). "
                "Changes are automatically saved to the original file."
            ),
            "temporary_plan_missing_title": "Temporary plan not found",
            "temporary_plan_missing": (
                "Imported plan {guid} is not listed. "
                "Try refreshing the list or close the .pow file."
            ),
            "no_open_file": "No file open",
            "open_file_first": "Open a .pow file first.",
            "select_temporary_plan": "Select the temporary plan",
            "select_temporary_plan_prompt": (
                "Select the temporary plan for the open .pow file "
                "and save the edited values first."
            ),
            "edit_in_progress": "Edit in progress",
            "confirm_inline_edit": "First confirm the table value with Enter and click Save values.",
            "save_failed": "Save failed",
            "save_dirty_pow_prompt": (
                "Save the current contents of the temporary plan to a new file? "
                "Values shown in the edit fields might not be included."
            ),
            "unsaved_values": "Unsaved values",
            "confirm_edited_values": "First confirm the edited values with Enter.",
            "save_edited_pow_as": "Save edited .pow as",
            "file_not_saved": "File not saved",
            "choose_new_filename": "Choose a new file name. Existing files are not overwritten.",
            "save_file_error": "Failed to save the file",
            "edited_plan_saved": "Edited plan saved: {path}",
            "file_saved_title": "File saved",
            "file_saved": "Saved: {path}",
            "close_dirty_pow_prompt": (
                "The temporary plan may contain unsaved changes. "
                "Closing it will discard them. Close the file?"
            ),
            "close_pow_prompt": "The temporary plan will be removed from Windows. Close the file?",
            "plan_status_unverified": "Could not check the status of the power plans.",
            "temporary_plan_active": (
                "The temporary plan is active. Activate another plan before closing."
            ),
            "delete_temporary_error": "Failed to delete the temporary plan",
            "temporary_guid_error": "{error}\nTemporary plan GUID: {guid}",
            "import_plan": "Import power plan",
            "import_plan_error": "Failed to import the plan",
            "imported": "Imported {name}.",
            "export_requires_admin_prompt": (
                "Exporting a power plan requires administrator rights. "
                "Restart the application as administrator?"
            ),
            "export_plan": "Export power plan",
            "export_requires_admin": "Export requires administrator rights",
            "retry_admin_message": "{error}\n\nRestart the application as administrator and try again.",
            "export_plan_error": "Failed to export the plan",
            "exported": "Exported {name} to {path}.",
            "windows_only": "This power plan manager is for Windows.",
        }

    @staticmethod
    def _visible_texts(language: str) -> dict[str, str]:
        return {"fi": Texts._finnish_texts, "en": Texts._english_texts}[language]()


TEXTS = Texts._finnish_texts()


GUID_PATTERN = r"[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}"
DISPLAY_SUBGROUP_GUID = "7516b95f-f776-4464-8c53-06167f40cc99"
PLAN_PATTERN = re.compile(
    rf"Power Scheme GUID:[ \t]*({GUID_PATTERN})[ \t]*"
    r"(?:\(([^\r\n]*)\))?[ \t]*(\*)?[ \t\r]*$",
    re.MULTILINE,
)
SUBGROUP_PATTERN = re.compile(
    rf"Subgroup GUID:\s*({GUID_PATTERN})\s*(?:\((.*?)\))?"
)
SETTING_PATTERN = re.compile(
    rf"Power Setting GUID:\s*({GUID_PATTERN})\s*(?:\((.*?)\))?"
)
AC_PATTERN = re.compile(r"Current AC Power Setting Index:\s*(0x[0-9a-fA-F]+)")
DC_PATTERN = re.compile(r"Current DC Power Setting Index:\s*(0x[0-9a-fA-F]+)")
UNIT_PATTERN = re.compile(r"Possible Settings units:\s*(.+)", re.IGNORECASE)


def uses_seconds(unit: str) -> bool:
    return unit.casefold().startswith(("sekun", "second", "sec"))


def hex_to_decimal(value: str) -> str:
    return str(int(value, 16))


def format_duration(seconds: int) -> str:
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


class PowerCfgError(RuntimeError):
    """Ilmaisee powercfg-komennon epäonnistumisen."""


def is_running_as_admin() -> bool:
    return bool(ctypes.windll.shell32.IsUserAnAdmin())


def requires_admin(error: PowerCfgError) -> bool:
    message = str(error).casefold()
    return any(
        marker in message
        for marker in (
            "0x522",
            "access is denied",
            "access denied",
            "etuoikeutta",
            "käyttö estetty",
            "requires elevation",
        )
    )


@dataclass(frozen=True)
class PowerPlan:
    guid: str
    name: str
    active: bool

    @property
    def label(self) -> str:
        active_marker = TEXTS["active_marker"] if self.active else ""
        return f"{self.name}{active_marker} — {self.guid}"


@dataclass(frozen=True)
class PowerSetting:
    guid: str
    name: str
    subgroup_guid: str
    subgroup_name: str
    ac_value: str
    dc_value: str
    unit: str = ""


def run_powercfg(*arguments: str) -> str:
    """Run powercfg without a shell and return its text output."""
    try:
        result = subprocess.run(
            ["powercfg", *arguments],
            capture_output=True,
            check=False,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
    except OSError as exc:
        raise PowerCfgError(TEXTS["powercfg_start_error"].format(error=exc)) from exc

    code_page = ctypes.windll.kernel32.GetOEMCP()
    try:
        output = "\n".join(
            part.decode(f"cp{code_page}")
            for part in (result.stdout, result.stderr)
            if part
        ).strip()
    except (LookupError, UnicodeDecodeError) as exc:
        raise PowerCfgError(
            TEXTS["powercfg_decode_error"].format(code_page=code_page, error=exc)
        ) from exc
    if result.returncode:
        raise PowerCfgError(
            output or TEXTS["powercfg_exit_error"].format(code=result.returncode)
        )
    return output


def parse_plans(output: str) -> list[PowerPlan]:
    plans = []
    for match in PLAN_PATTERN.finditer(output):
        guid, name, active_marker = match.groups()
        plans.append(
            PowerPlan(
                guid,
                (name or TEXTS["unnamed_plan"]).strip(),
                bool(active_marker),
            )
        )
    return plans


def parse_settings(output: str) -> list[PowerSetting]:
    settings = []
    subgroup_guid = ""
    subgroup_name = TEXTS["other_group"]
    setting_match: re.Match[str] | None = None
    setting_lines: list[str] = []

    def save_setting() -> None:
        if setting_match is None:
            return
        body = "\n".join(setting_lines)
        ac_match = AC_PATTERN.search(body)
        dc_match = DC_PATTERN.search(body)
        if ac_match is None or dc_match is None:
            return
        unit_match = UNIT_PATTERN.search(body)
        guid, name = setting_match.groups()
        settings.append(
            PowerSetting(
                guid=guid,
                name=(name or TEXTS["unnamed_setting"]).strip(),
                subgroup_guid=subgroup_guid,
                subgroup_name=subgroup_name,
                ac_value=hex_to_decimal(ac_match.group(1)),
                dc_value=hex_to_decimal(dc_match.group(1)),
                unit=unit_match.group(1).strip() if unit_match else "",
            )
        )

    for line in output.splitlines():
        subgroup_match = SUBGROUP_PATTERN.search(line)
        if subgroup_match:
            save_setting()
            setting_match = None
            setting_lines = []
            subgroup_guid, subgroup_name = subgroup_match.groups()
            subgroup_name = (subgroup_name or TEXTS["other_group"]).strip()
            continue

        match = SETTING_PATTERN.search(line)
        if match:
            save_setting()
            setting_match = match
            setting_lines = []
        elif setting_match is not None:
            setting_lines.append(line)

    save_setting()
    return settings


class PowerPlanManager:
    def __init__(self, root: tk.Tk, language: str = "fi") -> None:
        self.language = language
        TEXTS.update(Texts._visible_texts(language))
        self._text_widgets: list[tuple[ttk.Widget, str]] = []
        self._status_message: tuple[str, dict[str, object]] | None = ("ready", {})
        self.root = root
        self.root.title(TEXTS["window_title"])
        self.root.geometry("1040x720")
        self.plans: list[PowerPlan] = []
        self.settings: dict[str, PowerSetting] = {}
        self.plan_by_label: dict[str, PowerPlan] = {}
        self.selected_plan: PowerPlan | None = None
        self.selected_setting: PowerSetting | None = None
        self.inline_editor: ttk.Entry | None = None
        self.inline_item: str | None = None
        self.inline_column: str | None = None
        self.temporary_guid: str | None = None
        self.temporary_source: Path | None = None
        self.temporary_hash: bytes | None = None
        self.pow_dirty = False
        self.saving_values = False

        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)
        self.refresh_plans()

    def _translated_widget(self, widget: ttk.Widget, key: str) -> ttk.Widget:
        widget.configure(text=TEXTS[key])
        self._text_widgets.append((widget, key))
        return widget

    def _change_language(self, _event: tk.Event | None = None) -> None:
        self.language = "en" if self.language_combo.current() == 1 else "fi"
        TEXTS.update(Texts._visible_texts(self.language))
        self.root.title(TEXTS["window_title"])
        for widget, key in self._text_widgets:
            widget.configure(text=TEXTS[key])
        for column, key in (
            ("#0", "setting"), ("ac", "ac_column"),
            ("dc", "dc_column"), ("guid", "setting_guid"),
        ):
            self.settings_tree.heading(column, text=TEXTS[key])
        self.plan_by_label = {plan.label: plan for plan in self.plans}
        self.plan_combo["values"] = list(self.plan_by_label)
        if self.selected_plan is not None:
            self.plan_combo.set(self.selected_plan.label)
        if self.temporary_source is not None and self.temporary_guid is not None:
            self.file_status.set(
                TEXTS["editing_pow"].format(
                    path=self.temporary_source, guid=self.temporary_guid
                )
            )
        else:
            self.file_status.set(TEXTS["no_open_pow_status"])
        if self._status_message is not None:
            key, values = self._status_message
            self.status.set(TEXTS[key].format(**values))

    def _set_status(self, key: str, **values: object) -> None:
        self._status_message = (key, values)
        self.status.set(TEXTS[key].format(**values))

    def _set_external_status(self, text: str) -> None:
        self._status_message = None
        self.status.set(text)

    def _build_ui(self) -> None:
        container = ttk.Frame(self.root, padding=12)
        container.pack(fill=tk.BOTH, expand=True)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(2, weight=1)

        self._translated_widget(ttk.Label(container), "plan").grid(
            row=0, column=0, sticky="w"
        )
        plan_row = ttk.Frame(container)
        plan_row.grid(row=1, column=0, sticky="ew", pady=(4, 12))
        plan_row.columnconfigure(0, weight=1)

        self.plan_combo = ttk.Combobox(plan_row, state="readonly")
        self.plan_combo.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.plan_combo.bind("<<ComboboxSelected>>", self._on_plan_selected)
        self._translated_widget(ttk.Button(plan_row, command=self.refresh_plans), "refresh").grid(
            row=0, column=1, padx=3
        )
        self._translated_widget(ttk.Button(plan_row, command=self.activate_plan), "activate").grid(
            row=0, column=2, padx=3
        )
        self._translated_widget(ttk.Button(plan_row, command=self.import_plan), "import_pow").grid(
            row=0, column=3, padx=3
        )
        self._translated_widget(ttk.Button(plan_row, command=self.export_plan), "export_pow").grid(
            row=0, column=4, padx=(3, 0)
        )
        if not is_running_as_admin():
            self._translated_widget(
                ttk.Button(plan_row, command=self.restart_as_admin), "restart_admin"
            ).grid(row=0, column=5, padx=(3, 0))

        plan_actions = ttk.Frame(plan_row)
        plan_actions.grid(row=1, column=0, columnspan=5, sticky="w", pady=(8, 0))
        self._translated_widget(ttk.Button(plan_actions, command=self.add_plan), "add_plan").pack(
            side=tk.LEFT, padx=(0, 6)
        )
        self._translated_widget(ttk.Button(plan_actions, command=self.delete_plan), "delete_plan").pack(
            side=tk.LEFT
        )

        language_frame = ttk.Frame(plan_row)
        language_frame.grid(row=1, column=5, sticky="e", pady=(8, 0))
        self._translated_widget(ttk.Label(language_frame), "language").pack(side=tk.LEFT, padx=(0, 5))
        self.language_combo = ttk.Combobox(
            language_frame, values=("Suomi", "English"), state="readonly", width=9
        )
        self.language_combo.current(1 if self.language == "en" else 0)
        self.language_combo.pack(side=tk.LEFT)
        self.language_combo.bind("<<ComboboxSelected>>", self._change_language)

        file_row = ttk.Frame(container)
        file_row.grid(row=5, column=0, sticky="w", pady=(8, 0))
        self._translated_widget(ttk.Button(file_row, command=self.open_pow), "open_pow").pack(
            side=tk.LEFT, padx=(0, 6)
        )
        self._translated_widget(ttk.Button(file_row, command=self.save_pow), "save_pow_as").pack(
            side=tk.LEFT, padx=(0, 6)
        )
        self._translated_widget(ttk.Button(file_row, command=self.close_pow), "close_pow").pack(side=tk.LEFT)
        self.file_status = tk.StringVar(value=TEXTS["no_open_pow_status"])
        ttk.Label(container, textvariable=self.file_status, anchor="w").grid(
            row=6, column=0, sticky="ew", pady=(5, 0)
        )

        settings_frame = self._translated_widget(
            ttk.LabelFrame(container, padding=8), "settings"
        )
        settings_frame.grid(row=2, column=0, sticky="nsew")
        settings_frame.columnconfigure(0, weight=1)
        settings_frame.rowconfigure(0, weight=1)

        self.settings_tree = ttk.Treeview(
            settings_frame,
            columns=("ac", "dc", "guid"),
            show="tree headings",
            selectmode="browse",
        )
        self.settings_tree.heading("#0", text=TEXTS["setting"])
        self.settings_tree.heading("ac", text=TEXTS["ac_column"])
        self.settings_tree.heading("dc", text=TEXTS["dc_column"])
        self.settings_tree.heading("guid", text=TEXTS["setting_guid"])
        self.settings_tree.column("#0", width=400, minwidth=240)
        self.settings_tree.column("ac", width=115, anchor="center")
        self.settings_tree.column("dc", width=130, anchor="center")
        self.settings_tree.column("guid", width=280)
        self.settings_tree.grid(row=0, column=0, sticky="nsew")
        self.settings_tree.bind("<<TreeviewSelect>>", self._on_setting_selected)
        self.settings_tree.bind("<Double-1>", self._begin_inline_edit)

        scrollbar = ttk.Scrollbar(
            settings_frame, orient=tk.VERTICAL, command=self.settings_tree.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.settings_tree.configure(yscrollcommand=scrollbar.set)

        edit_frame = ttk.Frame(container, padding=(0, 12, 0, 0))
        edit_frame.grid(row=3, column=0, sticky="ew")
        self._translated_widget(ttk.Label(edit_frame), "ac_value").grid(
            row=0, column=0, sticky="w"
        )
        self._translated_widget(ttk.Label(edit_frame), "dc_value").grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )
        self.ac_entry = ttk.Entry(edit_frame, width=18)
        self.ac_entry.grid(row=1, column=0, sticky="w", pady=(4, 0))
        self.dc_entry = ttk.Entry(edit_frame, width=18)
        self.dc_entry.grid(row=1, column=1, sticky="w", padx=(10, 0), pady=(4, 0))
        for entry in (self.ac_entry, self.dc_entry):
            entry.bind("<Return>", self._autosave_entry)
            entry.bind("<FocusOut>", self._autosave_entry)
        self._translated_widget(ttk.Button(edit_frame, command=self.save_values), "save_values").grid(
            row=1, column=2, padx=(12, 0), pady=(4, 0)
        )
        self._translated_widget(ttk.Label(edit_frame), "edit_help").grid(
            row=2, column=0, columnspan=3, sticky="w", pady=(8, 0)
        )

        self.status = tk.StringVar(value=TEXTS["ready"])
        ttk.Label(container, textvariable=self.status, anchor="w").grid(
            row=4, column=0, sticky="ew", pady=(10, 0)
        )

    def _show_error(self, title: str, error: Exception) -> None:
        self._set_external_status(str(error))
        messagebox.showerror(title, str(error), parent=self.root)

    def refresh_plans(self) -> bool:
        previous_guid = self.selected_plan.guid if self.selected_plan else None
        try:
            self.plans = parse_plans(run_powercfg("/list"))
            if not self.plans:
                raise PowerCfgError(TEXTS["no_plans"])
        except PowerCfgError as exc:
            self._show_error(TEXTS["read_plans_error"], exc)
            return False

        self.plan_by_label = {plan.label: plan for plan in self.plans}
        labels = list(self.plan_by_label)
        self.plan_combo["values"] = labels
        plan = next(
            (item for item in self.plans if item.guid == previous_guid),
            next((item for item in self.plans if item.active), self.plans[0]),
        )
        self.plan_combo.set(plan.label)
        return self._load_selected_plan(plan)

    def _on_plan_selected(self, _event: tk.Event) -> None:
        plan = self.plan_by_label.get(self.plan_combo.get())
        if plan is not None:
            self._load_selected_plan(plan)

    def _load_selected_plan(self, plan: PowerPlan) -> bool:
        if self.inline_editor is not None:
            self._finish_inline_edit(save=False)
        try:
            output = run_powercfg("/query", plan.guid)
            parsed_settings = parse_settings(output)
            if not parsed_settings:
                raise PowerCfgError(TEXTS["no_settings"])
        except PowerCfgError as exc:
            previous_label = self.selected_plan.label if self.selected_plan else ""
            self.plan_combo.set(
                previous_label if previous_label in self.plan_by_label else ""
            )
            self._show_error(TEXTS["read_settings_error"], exc)
            return False

        self.selected_plan = plan
        self.settings = {setting.guid: setting for setting in parsed_settings}
        for item in self.settings_tree.get_children():
            self.settings_tree.delete(item)

        groups: dict[str, str] = {}
        for setting in sorted(
            parsed_settings,
            key=lambda item: item.subgroup_guid.casefold() != DISPLAY_SUBGROUP_GUID,
        ):
            if setting.subgroup_guid not in groups:
                groups[setting.subgroup_guid] = self.settings_tree.insert(
                    "",
                    tk.END,
                    text=f"{setting.subgroup_name}  [{setting.subgroup_guid}]",
                    open=True,
                )
            parent = groups[setting.subgroup_guid]
            self.settings_tree.insert(
                parent,
                tk.END,
                iid=setting.guid,
                text=setting.name,
                values=(
                    format_duration(int(setting.ac_value))
                    if uses_seconds(setting.unit)
                    else setting.ac_value,
                    format_duration(int(setting.dc_value))
                    if uses_seconds(setting.unit)
                    else setting.dc_value,
                    setting.guid,
                ),
            )
        self.selected_setting = None
        self.ac_entry.delete(0, tk.END)
        self.dc_entry.delete(0, tk.END)
        self._set_status("settings_loaded", count=len(parsed_settings), name=plan.name)
        return True

    def _on_setting_selected(self, _event: tk.Event | None) -> None:
        selected = self.settings_tree.selection()
        if not selected:
            return
        setting = self.settings.get(selected[0])
        if setting is None:
            return
        self.selected_setting = setting
        self.ac_entry.delete(0, tk.END)
        ac_value = self.settings_tree.set(selected[0], "#1")
        self.ac_entry.insert(0, ac_value)
        self.dc_entry.delete(0, tk.END)
        dc_value = self.settings_tree.set(selected[0], "#2")
        self.dc_entry.insert(0, dc_value)

    def _begin_inline_edit(self, event: tk.Event) -> None:
        column = self.settings_tree.identify_column(event.x)
        item = self.settings_tree.identify_row(event.y)
        if not item or column not in ("#1", "#2"):
            return
        bounds = self.settings_tree.bbox(item, column)
        setting = self.settings.get(item)
        if not bounds or setting is None:
            return

        self.settings_tree.selection_set(item)
        self._on_setting_selected(event)
        if uses_seconds(setting.unit):
            self._open_time_dialog(item, column, setting)
            return

        editor = ttk.Entry(self.settings_tree)
        editor.place(x=bounds[0], y=bounds[1], width=bounds[2], height=bounds[3])
        editor.insert(0, self.settings_tree.set(item, column))
        editor.select_range(0, tk.END)
        editor.focus_set()
        self.inline_editor = editor
        self.inline_item = item
        self.inline_column = column
        editor.bind("<Return>", self._commit_inline_edit)
        editor.bind("<Escape>", self._cancel_inline_edit)
        editor.bind("<FocusOut>", lambda _event: self._finish_inline_edit(save=True))

    def _open_time_dialog(
        self, item: str, column: str, setting: PowerSetting
    ) -> None:
        current = self.settings_tree.set(item, column)
        try:
            total = self._parse_value(current, TEXTS["time"], setting.unit)
        except ValueError as exc:
            self._show_error(TEXTS["invalid_value"], exc)
            return

        hours, remainder = divmod(total, 3600)
        minutes, seconds = divmod(remainder, 60)
        dialog = tk.Toplevel(self.root)
        dialog.title(TEXTS["edit_time"])
        dialog.transient(self.root)
        dialog.resizable(False, False)
        frame = ttk.Frame(dialog, padding=12)
        frame.grid(sticky="nsew")
        source = TEXTS["ac"] if column == "#1" else TEXTS["dc"]
        ttk.Label(frame, text=f"{setting.name} — {source}").grid(
            row=0, column=0, columnspan=3, sticky="w", pady=(0, 10)
        )
        values = (
            tk.StringVar(dialog, value=str(hours)),
            tk.StringVar(dialog, value=f"{minutes:02d}"),
            tk.StringVar(dialog, value=f"{seconds:02d}"),
        )
        for index, (label, maximum, variable) in enumerate(
            zip((TEXTS["hours"], TEXTS["minutes"], TEXTS["seconds"]), (0xFFFFFFFF // 3600, 59, 59), values)
        ):
            ttk.Label(frame, text=label).grid(row=1, column=index, sticky="w", padx=4)
            ttk.Spinbox(
                frame, from_=0, to=maximum, textvariable=variable, width=9
            ).grid(row=2, column=index, padx=4, pady=(4, 10))

        def confirm() -> None:
            text = ":".join(variable.get() for variable in values)
            try:
                number = self._parse_value(text, TEXTS["time"], setting.unit)
            except ValueError as exc:
                messagebox.showerror(TEXTS["invalid_time"], str(exc), parent=dialog)
                return
            dialog.destroy()
            if number != total:
                self._apply_inline_value(item, column, format_duration(number))

        ttk.Button(frame, text=TEXTS["ok"], command=confirm).grid(row=3, column=1, padx=4)
        ttk.Button(frame, text=TEXTS["cancel"], command=dialog.destroy).grid(
            row=3, column=2, padx=4
        )
        dialog.bind("<Return>", lambda _event: confirm())
        dialog.bind("<Escape>", lambda _event: dialog.destroy())
        dialog.grab_set()

    def _commit_inline_edit(self, _event: tk.Event) -> str:
        self._finish_inline_edit(save=True)
        return "break"

    def _cancel_inline_edit(self, _event: tk.Event) -> str:
        self._finish_inline_edit(save=False)
        return "break"

    def _finish_inline_edit(self, save: bool) -> None:
        editor = self.inline_editor
        item = self.inline_item
        column = self.inline_column
        if editor is None:
            return

        value = editor.get()
        self.inline_editor = None
        self.inline_item = None
        self.inline_column = None
        editor.destroy()
        if not save or item is None or column is None:
            return

        self._apply_inline_value(item, column, value)

    def _apply_inline_value(self, item: str, column: str, value: str) -> None:
        setting = self.settings.get(item)
        if setting is None:
            return
        label = TEXTS["ac_value"] if column == "#1" else TEXTS["dc_value"]
        try:
            number = self._parse_value(value, label, setting.unit)
        except ValueError as exc:
            self._show_error(TEXTS["invalid_value"], exc)
            return

        display_value = (
            format_duration(number) if uses_seconds(setting.unit) else str(number)
        )
        self.settings_tree.set(item, column, display_value)
        self.selected_setting = setting
        for entry, name in ((self.ac_entry, "#1"), (self.dc_entry, "#2")):
            entry.delete(0, tk.END)
            entry.insert(0, self.settings_tree.set(item, name))
        self._autosave_entry(None)

    def _autosave_entry(self, _event: tk.Event | None) -> None:
        if (
            self.saving_values
            or self.selected_plan is None
            or self.selected_setting is None
        ):
            return
        setting = self.selected_setting
        try:
            ac = self._parse_value(self.ac_entry.get(), TEXTS["ac_value"], setting.unit)
            dc = self._parse_value(self.dc_entry.get(), TEXTS["dc_value"], setting.unit)
        except ValueError as exc:
            self._show_error(TEXTS["invalid_value"], exc)
            return
        if (
            ac != int(setting.ac_value)
            or dc != int(setting.dc_value)
            or (self.pow_dirty and self.selected_plan.guid == self.temporary_guid)
        ):
            self.save_values()

    def _write_original_pow(self) -> None:
        source = self.temporary_source
        guid = self.temporary_guid
        expected_hash = self.temporary_hash
        if source is None or guid is None or expected_hash is None:
            raise PowerCfgError(TEXTS["pow_not_found"])
        try:
            with tempfile.TemporaryDirectory(prefix=".power100-", dir=source.parent) as folder:
                exported = Path(folder) / "export.pow"
                run_powercfg("/export", str(exported), guid)
                data = exported.read_bytes()
                if not data:
                    raise PowerCfgError(TEXTS["empty_pow"])
                if hashlib.sha256(source.read_bytes()).digest() != expected_hash:
                    raise PowerCfgError(TEXTS["pow_changed"])
                exported.replace(source)
                self.temporary_hash = hashlib.sha256(data).digest()
        except OSError as exc:
            raise PowerCfgError(TEXTS["pow_save_error"].format(error=exc)) from exc

    def _parse_value(self, value: str, label: str, unit: str = "") -> int:
        try:
            text = value.strip()
            if uses_seconds(unit) and ":" in text:
                parts = text.split(":")
                if len(parts) != 3:
                    raise ValueError
                hours, minutes, seconds = (int(part, 10) for part in parts)
                if hours < 0 or not 0 <= minutes < 60 or not 0 <= seconds < 60:
                    raise ValueError
                number = hours * 3600 + minutes * 60 + seconds
            else:
                number = int(text, 0)
        except ValueError as exc:
            raise ValueError(TEXTS["value_format_error"].format(label=label)) from exc
        if not 0 <= number <= 0xFFFFFFFF:
            raise ValueError(TEXTS["value_range_error"].format(label=label))
        return number

    def save_values(self) -> None:
        if self.selected_plan is None or self.selected_setting is None:
            messagebox.showinfo(
                TEXTS["select_setting"],
                TEXTS["select_setting_to_save"],
                parent=self.root,
            )
            return
        try:
            setting = self.selected_setting
            ac_value = self._parse_value(
                self.ac_entry.get(), TEXTS["ac_value"], setting.unit
            )
            dc_value = self._parse_value(
                self.dc_entry.get(), TEXTS["dc_value"], setting.unit
            )
        except ValueError as exc:
            self._show_error(TEXTS["invalid_value"], exc)
            return

        self.saving_values = True
        is_pow_edit = (
            self.temporary_guid is not None
            and self.selected_plan.guid == self.temporary_guid
        )
        writes_started = False
        try:
            if is_pow_edit:
                self.pow_dirty = True
            writes_started = True
            run_powercfg(
                "/setacvalueindex",
                self.selected_plan.guid,
                setting.subgroup_guid,
                setting.guid,
                str(ac_value),
            )
            run_powercfg(
                "/setdcvalueindex",
                self.selected_plan.guid,
                setting.subgroup_guid,
                setting.guid,
                str(dc_value),
            )
            plan = self.selected_plan
            plans = parse_plans(run_powercfg("/list"))
            active_plans = [item for item in plans if item.active]
            if len(active_plans) != 1:
                raise PowerCfgError(TEXTS["active_plan_unverified"])
            current_plan = next(
                (item for item in plans if item.guid.casefold() == plan.guid.casefold()),
                None,
            )
            if current_plan is None:
                raise PowerCfgError(TEXTS["edited_plan_missing"])
            if active_plans[0].guid.casefold() == plan.guid.casefold():
                run_powercfg("/setactive", plan.guid)
            actual_settings = parse_settings(run_powercfg("/query", plan.guid))
            actual = next(
                (
                    item
                    for item in actual_settings
                    if item.guid.casefold() == setting.guid.casefold()
                    and item.subgroup_guid.casefold() == setting.subgroup_guid.casefold()
                ),
                None,
            )
            if actual is None:
                raise PowerCfgError(TEXTS["saved_setting_unverified"])
            if int(actual.ac_value) != ac_value or int(actual.dc_value) != dc_value:
                raise PowerCfgError(
                    TEXTS["values_not_preserved"].format(
                        ac=ac_value, actual_ac=actual.ac_value,
                        dc=dc_value, actual_dc=actual.dc_value,
                    )
                )
            if is_pow_edit:
                self._write_original_pow()
                self.pow_dirty = False
            self.plans = plans
            self.plan_by_label = {item.label: item for item in plans}
            self.plan_combo["values"] = list(self.plan_by_label)
            self.plan_combo.set(current_plan.label)
            if self._load_selected_plan(current_plan):
                if actual.guid in self.settings:
                    self.settings_tree.selection_set(actual.guid)
                    self._on_setting_selected(None)
                if is_pow_edit:
                    self._set_status("pow_saved", path=self.temporary_source)
                elif current_plan.active:
                    self._set_status("active_values_saved", name=current_plan.name)
                else:
                    self._set_status("inactive_values_saved", name=current_plan.name)
        except PowerCfgError as exc:
            if is_pow_edit:
                exc = PowerCfgError(
                    TEXTS["pow_save_incomplete"].format(error=exc)
                )
            elif writes_started:
                exc = PowerCfgError(
                    TEXTS["save_partially_failed"].format(error=exc)
                )
            if requires_admin(exc) and not is_running_as_admin() and self.temporary_guid is None:
                if messagebox.askyesno(
                    TEXTS["save_requires_admin"],
                    TEXTS["retry_as_admin"].format(error=exc),
                    parent=self.root,
                ):
                    self.restart_as_admin(
                        (self.selected_plan.guid, setting.guid, str(ac_value), str(dc_value))
                    )
                else:
                    self._show_error(TEXTS["save_setting_error"], exc)
            else:
                self._show_error(TEXTS["save_setting_error"], exc)
        finally:
            self.saving_values = False

    def save_pending_edit(
        self, plan_guid: str, setting_guid: str, ac_value: str, dc_value: str
    ) -> None:
        plan = next((item for item in self.plans if item.guid == plan_guid), None)
        if plan is None or not self._load_selected_plan(plan):
            return
        setting = self.settings.get(setting_guid)
        if setting is None:
            self._show_error(
                TEXTS["restore_edit_error"],
                PowerCfgError(TEXTS["selected_setting_missing"]),
            )
            return

        def restore_and_save() -> None:
            self.settings_tree.selection_set(setting_guid)
            self.selected_setting = setting
            for entry, value in (
                (self.ac_entry, ac_value),
                (self.dc_entry, dc_value),
            ):
                entry.delete(0, tk.END)
                entry.insert(0, value)
            self.save_values()

        self.root.after_idle(restore_and_save)

    def restart_as_admin(
        self, pending_edit: tuple[str, str, str, str] | None = None
    ) -> None:
        executable = sys.executable
        if getattr(sys, "frozen", False):
            arguments = sys.argv[1:]
        else:
            arguments = [str(Path(__file__).resolve()), *sys.argv[1:]]
        arguments.extend(("--language", self.language))
        if pending_edit is not None:
            arguments.extend(("--save-edit", *pending_edit))
        parameters = subprocess.list2cmdline(arguments)
        result = ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            executable,
            parameters,
            str(Path(__file__).resolve().parent),
            1,
        )
        if result <= 32:
            self._show_error(
                TEXTS["launch_error"],
                PowerCfgError(TEXTS["admin_launch_error"].format(code=result)),
            )
            return
        self.root.destroy()

    def activate_plan(self) -> None:
        if self.selected_plan is None:
            return
        if self.selected_plan.guid == self.temporary_guid:
            messagebox.showwarning(
                TEXTS["temporary_plan"],
                TEXTS["cannot_activate_temporary"],
                parent=self.root,
            )
            return
        try:
            run_powercfg("/setactive", self.selected_plan.guid)
        except PowerCfgError as exc:
            self._show_error(TEXTS["activate_error"], exc)
            return
        self._set_status("activated", name=self.selected_plan.name)
        self.refresh_plans()

    def add_plan(self) -> None:
        if self.selected_plan is None:
            messagebox.showinfo(
                TEXTS["select_plan"],
                TEXTS["select_plan_to_copy"],
                parent=self.root,
            )
            return
        source = self.selected_plan
        name = simpledialog.askstring(
            TEXTS["add_plan"],
            TEXTS["add_plan_prompt"].format(name=source.name),
            initialvalue=TEXTS["plan_copy_name"].format(name=source.name),
            parent=self.root,
        )
        if name is None:
            return
        name = name.strip()
        if not name or "\x00" in name or "\n" in name or "\r" in name:
            self._show_error(
                TEXTS["invalid_name"],
                ValueError(TEXTS["invalid_plan_name"]),
            )
            return
        guid = str(uuid.uuid4())
        try:
            run_powercfg("/duplicatescheme", source.guid, guid)
        except PowerCfgError as exc:
            if requires_admin(exc):
                exc = PowerCfgError(TEXTS["add_requires_admin"].format(error=exc))
            self._show_error(TEXTS["add_plan_error"], exc)
            return
        try:
            run_powercfg("/changename", guid, name)
        except PowerCfgError as exc:
            self.refresh_plans()
            self._show_error(
                TEXTS["rename_plan_error"],
                PowerCfgError(TEXTS["rename_plan_failed"].format(error=exc, guid=guid)),
            )
            return
        if not self.refresh_plans():
            return
        plan = next((p for p in self.plans if p.guid.casefold() == guid.casefold()), None)
        if plan is None:
            self._show_error(
                TEXTS["new_plan_missing_title"],
                PowerCfgError(TEXTS["new_plan_missing"].format(guid=guid)),
            )
            return
        self.plan_combo.set(plan.label)
        if self._load_selected_plan(plan):
            self._set_status("plan_added", name=plan.name)

    def _plan_for_deletion(self, guid: str) -> PowerPlan:
        plans = parse_plans(run_powercfg("/list"))
        active = [plan for plan in plans if plan.active]
        if len(active) != 1:
            raise PowerCfgError(TEXTS["active_plan_unverified"])
        plan = next((p for p in plans if p.guid.casefold() == guid.casefold()), None)
        if plan is None:
            raise PowerCfgError(TEXTS["selected_plan_missing"])
        if plan.active:
            raise PowerCfgError(TEXTS["cannot_delete_active"])
        if self.temporary_guid and guid.casefold() == self.temporary_guid.casefold():
            raise PowerCfgError(TEXTS["cannot_delete_temporary"])
        return plan

    def delete_plan(self) -> None:
        if self.selected_plan is None:
            messagebox.showinfo(
                TEXTS["select_plan"],
                TEXTS["select_plan_to_delete"],
                parent=self.root,
            )
            return
        guid = self.selected_plan.guid
        try:
            plan = self._plan_for_deletion(guid)
        except PowerCfgError as exc:
            self._show_error(TEXTS["cannot_delete_plan"], exc)
            return

        if not messagebox.askyesno(
            TEXTS["delete_plan"],
            TEXTS["delete_plan_prompt"].format(name=plan.name, guid=plan.guid),
            default=messagebox.NO,
            parent=self.root,
        ):
            return
        try:
            self._plan_for_deletion(guid)
            run_powercfg("/delete", guid)
        except PowerCfgError as exc:
            if requires_admin(exc):
                exc = PowerCfgError(TEXTS["delete_requires_admin"].format(error=exc))
            self._show_error(TEXTS["delete_plan_error"], exc)
            return
        self.selected_plan = None
        self.selected_setting = None
        self.settings = {}
        for item in self.settings_tree.get_children():
            self.settings_tree.delete(item)
        self.ac_entry.delete(0, tk.END)
        self.dc_entry.delete(0, tk.END)
        if self.refresh_plans():
            self._set_status("plan_deleted", name=plan.name)

    def open_pow(self) -> None:
        if self.temporary_guid is not None:
            messagebox.showinfo(
                TEXTS["file_already_open"],
                TEXTS["close_existing_pow"],
                parent=self.root,
            )
            return
        if not is_running_as_admin():
            if messagebox.askyesno(
                TEXTS["admin_required"],
                TEXTS["open_requires_admin"],
                parent=self.root,
            ):
                self.restart_as_admin()
            return
        path = filedialog.askopenfilename(
            parent=self.root,
            title=TEXTS["open_pow"],
            filetypes=((TEXTS["power_plan_files"], "*.pow"), (TEXTS["all_files"], "*.*")),
        )
        if not path:
            return
        source = Path(path).resolve()
        guid = str(uuid.uuid4())
        try:
            source_hash = hashlib.sha256(source.read_bytes()).digest()
            run_powercfg("/import", str(source), guid)
        except (OSError, PowerCfgError) as exc:
            self._show_error(TEXTS["open_file_error"], exc)
            return

        self.temporary_guid = guid
        self.temporary_source = source
        self.temporary_hash = source_hash
        self.pow_dirty = False
        self.file_status.set(
            TEXTS["editing_pow"].format(path=source, guid=guid)
        )
        self.refresh_plans()
        plan = next((p for p in self.plans if p.guid.casefold() == guid.casefold()), None)
        if plan is None:
            self._show_error(
                TEXTS["temporary_plan_missing_title"],
                PowerCfgError(TEXTS["temporary_plan_missing"].format(guid=guid)),
            )
            return
        self.plan_combo.set(plan.label)
        self._load_selected_plan(plan)

    def save_pow(self) -> None:
        if self.temporary_guid is None or self.temporary_source is None:
            messagebox.showinfo(
                TEXTS["no_open_file"], TEXTS["open_file_first"], parent=self.root
            )
            return
        if self.selected_plan is None or self.selected_plan.guid != self.temporary_guid:
            messagebox.showinfo(
                TEXTS["select_temporary_plan"],
                TEXTS["select_temporary_plan_prompt"],
                parent=self.root,
            )
            return
        if self.inline_editor is not None:
            messagebox.showwarning(
                TEXTS["edit_in_progress"],
                TEXTS["confirm_inline_edit"],
                parent=self.root,
            )
            return
        if self.pow_dirty:
            if not messagebox.askyesno(
                TEXTS["save_failed"],
                TEXTS["save_dirty_pow_prompt"],
                parent=self.root,
            ):
                return
        else:
            try:
                for setting in self.settings.values():
                    ac_text = self.settings_tree.set(setting.guid, "#1")
                    dc_text = self.settings_tree.set(setting.guid, "#2")
                    if self.selected_setting == setting:
                        ac_text, dc_text = self.ac_entry.get(), self.dc_entry.get()
                    if (
                        self._parse_value(ac_text, TEXTS["ac_value"], setting.unit)
                        != int(setting.ac_value)
                        or self._parse_value(dc_text, TEXTS["dc_value"], setting.unit)
                        != int(setting.dc_value)
                    ):
                        messagebox.showwarning(
                            TEXTS["unsaved_values"],
                            TEXTS["confirm_edited_values"],
                            parent=self.root,
                        )
                        return
            except ValueError as exc:
                self._show_error(TEXTS["invalid_value"], exc)
                return
        path = filedialog.asksaveasfilename(
            parent=self.root,
            title=TEXTS["save_edited_pow_as"],
            initialdir=str(self.temporary_source.parent),
            initialfile=f"{self.temporary_source.stem}_muokattu.pow",
            defaultextension=".pow",
            filetypes=((TEXTS["power_plan_files"], "*.pow"), (TEXTS["all_files"], "*.*")),
        )
        if not path:
            return
        destination = Path(path).resolve()
        if destination == self.temporary_source or destination.exists():
            self._show_error(
                TEXTS["file_not_saved"],
                PowerCfgError(TEXTS["choose_new_filename"]),
            )
            return
        try:
            run_powercfg("/export", str(destination), self.temporary_guid)
        except PowerCfgError as exc:
            self._show_error(TEXTS["save_file_error"], exc)
            return
        self._set_status("edited_plan_saved", path=destination)
        messagebox.showinfo(
            TEXTS["file_saved_title"], TEXTS["file_saved"].format(path=destination), parent=self.root
        )

    def close_pow(self) -> bool:
        if self.temporary_guid is None:
            return True
        guid = self.temporary_guid
        if not messagebox.askyesno(
            TEXTS["close_pow"],
            (
                TEXTS["close_dirty_pow_prompt"]
                if self.pow_dirty
                else TEXTS["close_pow_prompt"]
            ),
            parent=self.root,
        ):
            return False
        try:
            plans = parse_plans(run_powercfg("/list"))
            if not plans:
                raise PowerCfgError(TEXTS["plan_status_unverified"])
            temporary = next((p for p in plans if p.guid.casefold() == guid.casefold()), None)
            if temporary is not None:
                if temporary.active:
                    raise PowerCfgError(TEXTS["temporary_plan_active"])
                run_powercfg("/delete", guid)
        except PowerCfgError as exc:
            self._show_error(
                TEXTS["delete_temporary_error"],
                PowerCfgError(TEXTS["temporary_guid_error"].format(error=exc, guid=guid)),
            )
            return False
        self.temporary_guid = None
        self.temporary_source = None
        self.temporary_hash = None
        self.pow_dirty = False
        self.file_status.set(TEXTS["no_open_pow_status"])
        self.selected_plan = None
        self.refresh_plans()
        return True

    def close_window(self) -> None:
        if self.close_pow():
            self.root.destroy()

    def import_plan(self) -> None:
        initial_file = Path("C:/scheme.pow")
        path = filedialog.askopenfilename(
            parent=self.root,
            title=TEXTS["import_plan"],
            initialdir=str(initial_file.parent) if initial_file.exists() else None,
            initialfile=initial_file.name if initial_file.exists() else "",
            filetypes=((TEXTS["power_plan_files"], "*.pow"), (TEXTS["all_files"], "*.*")),
        )
        if not path:
            return
        try:
            output = run_powercfg("/import", path)
        except PowerCfgError as exc:
            self._show_error(TEXTS["import_plan_error"], exc)
            return
        self.refresh_plans()
        if output:
            self._set_external_status(output)
        else:
            self._set_status("imported", name=Path(path).name)

    def export_plan(self) -> None:
        if self.selected_plan is None:
            return
        if not is_running_as_admin():
            if messagebox.askyesno(
                TEXTS["admin_required"],
                TEXTS["export_requires_admin_prompt"],
                parent=self.root,
            ):
                self.restart_as_admin()
            return
        path = filedialog.asksaveasfilename(
            parent=self.root,
            title=TEXTS["export_plan"],
            defaultextension=".pow",
            initialfile=f"{self.selected_plan.name}.pow",
            filetypes=((TEXTS["power_plan_files"], "*.pow"), (TEXTS["all_files"], "*.*")),
        )
        if not path:
            return
        try:
            output = run_powercfg("/export", path, self.selected_plan.guid)
        except PowerCfgError as exc:
            if requires_admin(exc):
                self._show_error(
                    TEXTS["export_requires_admin"],
                    PowerCfgError(TEXTS["retry_admin_message"].format(error=exc)),
                )
            else:
                self._show_error(TEXTS["export_plan_error"], exc)
            return
        if output:
            self._set_external_status(output)
        else:
            self._set_status("exported", name=self.selected_plan.name, path=path)


def main() -> None:
    if not hasattr(subprocess, "CREATE_NO_WINDOW"):
        raise SystemExit(TEXTS["windows_only"])
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--save-edit", nargs=4)
    parser.add_argument("--language", choices=("fi", "en"), default="fi")
    arguments, _unknown = parser.parse_known_args()
    root = tk.Tk()
    manager = PowerPlanManager(root, language=arguments.language)
    if arguments.save_edit is not None:
        root.after_idle(manager.save_pending_edit, *arguments.save_edit)
    root.mainloop()


if __name__ == "__main__":
    main()