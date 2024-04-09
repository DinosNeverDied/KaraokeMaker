from KaraokeMaker import *
import LoggingSettings as LoggingSettings
from os import path


script_directory = os.path.dirname(os.path.abspath(__file__))
root_directory = Path(script_directory).parent.absolute()
verses_path = path.join(root_directory, r"VideoProduction\Departure\Verses.json")

LoggingSettings.setup()

path = rename_path(verses_path, r"<name>_with_translations<extension>")

Add_Translations = True
Add_Translations = False

if Add_Translations:
    load_verses_from_json(verses_path, True, None)
else:
    # Run the application
    karaoker_maker = KaraokerMaker()
