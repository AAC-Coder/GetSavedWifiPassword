"""
Wi-Fi Password Retriever for Windows
Works on Windows 10 and Windows 11
Run this script as Administrator for best results.
"""

import subprocess
import re


def get_wifi_passwords():
    print("=" * 55)
    print("       SAVED Wi-Fi PROFILES & PASSWORDS")
    print("=" * 55)

    # Step 1: Get all saved Wi-Fi profile names
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "profiles"],
            capture_output=True, text=True
        )
    except FileNotFoundError:
        print("ERROR: 'netsh' command not found. Are you on Windows?")
        return

    # Extract profile names using regex
    profiles = re.findall(r"All User Profile\s*:\s(.+)", result.stdout)

    if not profiles:
        print("No saved Wi-Fi profiles found on this PC.")
        return

    print(f"\nFound {len(profiles)} saved Wi-Fi network(s):\n")
    print(f"{'#':<4} {'SSID (Network Name)':<35} {'Password'}")
    print("-" * 65)

    for index, profile in enumerate(profiles, start=1):
        profile = profile.strip()

        # Step 2: Get password for each profile
        try:
            detail = subprocess.run(
                ["netsh", "wlan", "show", "profile",
                 f"name={profile}", "key=clear"],
                capture_output=True, text=True
            )
            # Extract the password (Key Content)
            password_match = re.search(
                r"Key Content\s*:\s(.+)", detail.stdout
            )
            password = password_match.group(1).strip() if password_match else "(No password / Open network)"
        except Exception:
            password = "(Could not retrieve)"

        print(f"{index:<4} {profile:<35} {password}")

    print("-" * 65)
    print("\nTIP: If a password shows as blank, try running this")
    print("script as Administrator (right-click > Run as Admin).\n")


if __name__ == "__main__":
    get_wifi_passwords()
