# The signed Firefox extension matches the extension source in the product repository
import importlib.util
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).parents[2]


def _app_dir() -> Path:
    spec = importlib.util.spec_from_file_location("dps_site", ROOT / "tools/site.py")
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.find_app()


# Mozilla signs a version once: a change to the extension needs a new version, then its signature
def test_the_signed_extension_is_the_source_of_its_version() -> None:
    extension = _app_dir() / "extension"

    with ZipFile(ROOT / "site/download/discord-profile-studio.xpi") as archive:
        names = [name for name in archive.namelist() if not name.startswith("META-INF/")]
        signed = {name: archive.read(name) for name in names}

    source = {path.name: path.read_bytes() for path in extension.iterdir()}
    assert "META-INF/mozilla.rsa" in archive.namelist()
    manifests = [json.loads(files.pop("manifest.json")) for files in (signed, source)]

    if manifests[0]["version"] == manifests[1]["version"]:
        assert manifests[0] == manifests[1]
        assert signed == source
