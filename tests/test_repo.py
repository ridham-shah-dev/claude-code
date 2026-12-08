"""Checks for the skills repo. Run:  python -m unittest discover -s tests -v"""
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def manifest():
    rows = []
    with open(os.path.join(ROOT, "skills.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line and not line.startswith("#"):
                name, src, inst, note = (line.split("|") + [""])[:4]
                rows.append((name, src, inst))
    return rows


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def front_matter(path):
    text = read(path)
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    return m.group(1) if m else ""


class SkillFiles(unittest.TestCase):
    def test_six_skills_listed(self):
        self.assertEqual(len(manifest()), 6)

    def test_each_skill_has_name_and_description(self):
        for name, src, inst in manifest():
            md = os.path.join(ROOT, src, "SKILL.md")
            self.assertTrue(os.path.isfile(md), f"{name}: no SKILL.md at {src}")
            fm = front_matter(md)
            self.assertRegex(fm, r"(?m)^name:\s*\S", f"{name}: no name in front matter")
            self.assertRegex(fm, r"(?m)^description:\s*\S", f"{name}: no description in front matter")

    def test_skill_name_matches_install_name(self):
        for name, src, inst in manifest():
            fm = front_matter(os.path.join(ROOT, src, "SKILL.md"))
            m = re.search(r"(?m)^name:\s*[\"']?([^\"'\r\n]+)", fm)
            self.assertEqual(m.group(1).strip(), inst, name)

    def test_every_skill_is_in_readme(self):
        readme = read(os.path.join(ROOT, "README.md"))
        for name, src, inst in manifest():
            self.assertIn(name, readme, f"{name} is not mentioned in README.md")

    def test_readme_images_and_links_exist(self):
        readme = read(os.path.join(ROOT, "README.md"))
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)|src=\"([^\"]+)\"", readme):
            t = target[0] or target[1]
            if t and not t.startswith(("http", "mailto:")):
                self.assertTrue(os.path.exists(os.path.join(ROOT, t)), f"README links to missing file: {t}")


def run_installer(cmd, home):
    env = dict(os.environ, HOME=home, USERPROFILE=home)
    return subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)


def check_installed(case, home):
    skills = os.path.join(home, ".claude", "skills")
    for name, src, inst in manifest():
        if name == "vote-loop-2d":
            continue
        case.assertTrue(os.path.isfile(os.path.join(skills, inst, "SKILL.md")), f"{inst} was not installed")


@unittest.skipUnless(shutil.which("sh"), "sh not found")
class ShellInstaller(unittest.TestCase):
    def test_install_all(self):
        with tempfile.TemporaryDirectory() as home:
            r = run_installer(["sh", "install.sh", "all"], home)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            check_installed(self, home)

    def test_unknown_name_fails(self):
        with tempfile.TemporaryDirectory() as home:
            self.assertNotEqual(run_installer(["sh", "install.sh", "nope"], home).returncode, 0)


PS = shutil.which("pwsh") or shutil.which("powershell")


@unittest.skipUnless(PS, "PowerShell not found")
class PowerShellInstaller(unittest.TestCase):
    def test_install_all(self):
        with tempfile.TemporaryDirectory() as home:
            r = run_installer([PS, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "install.ps1", "all"], home)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            check_installed(self, home)


if __name__ == "__main__":
    unittest.main()
