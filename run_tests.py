import os
import subprocess
import sys
import webbrowser

# Configuration
REPORTS_DIR = "./reports"
ALLURE_RESULTS = os.path.join(REPORTS_DIR, "allure-results")
ALLURE_REPORT = os.path.join(REPORTS_DIR, "allure-report")

def activate_virtual_environment():
    """Check for either venv or .venv and return activation path"""
    for venv_name in ["venv", ".venv"]:
        activate_path = os.path.join(venv_name, "Scripts", "activate") if sys.platform == "win32" else os.path.join(
            venv_name, "bin", "activate")

        if os.path.exists(activate_path):
            print(f"🐍 Activating virtual environment: {activate_path}")
            if sys.platform == "win32":
                os.system(f"call {activate_path}")
            else:
                os.system(f"source {activate_path}")

def setup_directories():
    """Create necessary directories if they don't exist"""
    try:
        os.makedirs(ALLURE_RESULTS, exist_ok=True)
        os.makedirs(ALLURE_REPORT, exist_ok=True)
        print(f"📂 Created directories: {ALLURE_RESULTS}, {ALLURE_REPORT}")
    except Exception as e:
        print(f"❌ Failed to create directories: {e}")
        sys.exit(1)

def run_tests():
    """Run pytest with Allure reporting"""
    print("🚀 Running pytest with Allure...")
    try:
        cmd = ["pytest", "-v", f"--alluredir={ALLURE_RESULTS}", "--clean-alluredir"]
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Tests completed with failures (exit code {e.returncode})")
        # Continue to generate report even if tests fail

def generate_report():
    """Generate Allure report"""
    print("📊 Generating Allure report...")

    # Use 'allure.bat' on Windows, 'allure' on other platforms
    allure_cmd = "allure.bat" if sys.platform == "win32" else "allure"

    try:
        cmd = [allure_cmd, "generate", ALLURE_RESULTS, "--clean", "-o", ALLURE_REPORT]
        subprocess.run(cmd, check=True)
        print(f"✅ Report generated at: {os.path.join(ALLURE_REPORT, 'index.html')}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to generate Allure report: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("❌ Allure command not found. Please install Allure first.")
        sys.exit(1)

# def open_report():
#     """Open the generated report in default browser"""
#     report_path = os.path.join(ALLURE_REPORT, "index.html")
#     if os.path.exists(report_path):
#         print(f"🌐 Opening report in browser: {report_path}")
#         webbrowser.open(f"file://{os.path.abspath(report_path)}")
#     else:
#         print("❌ No report found to open")

def main():
    activate_virtual_environment()
    setup_directories()
    run_tests()
    generate_report()

    # open_report()
    # # Keep terminal open on Windows
    # if sys.platform == "win32":
    #     input("Press Enter to exit...")


if __name__ == "__main__":
    main()
