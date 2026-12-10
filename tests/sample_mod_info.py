"""
import json
import zipfile

def detect_mod_loader(jar_path: str) -> str:
    with zipfile.ZipFile(jar_path, "r") as jar:
        files = set(jar.namelist())

        if "fabric.mod.json" in files:
            data = json.loads(jar.read("fabric.mod.json").decode("utf-8"))
            mc_version = data.get("depends", {}).get("minecraft", "Unknown")
            return f"Fabric (MC: {mc_version})"

        if "quilt.mod.json" in files:
            return "Quilt"

        if "META-INF/neoforge.mods.toml" in files:
            return "NeoForge"

        if "META-INF/mods.toml" in files:
            content = jar.read("META-INF/mods.toml").decode("utf-8", errors="ignore")
            if 'modId="neoforge"' in content or "modId = 'neoforge'" in content:
                return "NeoForge"
            return "Forge"

        if "mcmod.info" in files:
            return "Legacy Forge (1.12.2 or older)"

    return "Unknown / Not a standard mod"
"""
sample = ['a','b','c','d','e']
for x, data in enumerate(sample):
    print(f"{x}: {data}")
