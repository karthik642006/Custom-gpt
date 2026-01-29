import os
import subprocess
import shutil
from pathlib import Path

class Sandbox:
    def __init__(self, work_dir: str = "sandbox/django"):
        self.work_dir = Path(work_dir)
        self.django_repo = "https://github.com/django/django.git"

    def setup(self):
        if not self.work_dir.exists():
            print(f"Cloning Django into {self.work_dir}...")
            self.work_dir.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["git", "clone", "--depth", "1", self.django_repo, str(self.work_dir)], check=True)

            # Install django in editable mode
            print("Installing Django in editable mode...")
            subprocess.run(["pip", "install", "-e", str(self.work_dir)], check=True)
        else:
            print("Django already cloned.")

    def run_tests(self, test_labels: list[str] = None) -> str:
        if not test_labels:
            test_labels = ["tests/docs"] # Default to some small tests

        cmd = ["python", str(self.work_dir / "tests/runtests.py")] + test_labels
        print(f"Running tests: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout + result.stderr

    def apply_patch(self, patch_content: str):
        """
        Applies the generated fix to the Django codebase.
        For MVP, we expect a simple format or we just log it.
        """
        print("Applying patch to sandbox...")
        patch_file = self.work_dir / "fix.patch"
        with open(patch_file, "w") as f:
            f.write(patch_content)

        try:
            # Try applying as a git patch
            subprocess.run(["git", "apply", str(patch_file)], cwd=self.work_dir, check=True)
            print("Patch applied successfully via git apply.")
        except subprocess.CalledProcessError:
            print("Failed to apply patch via git apply. Manual intervention or better parsing needed.")

if __name__ == "__main__":
    # Testing sandbox setup (optional, might take time)
    # sb = Sandbox()
    # sb.setup()
    pass
