import requests

website = input("Enter Website URL (e.g., https://example.com): ")

directories = [
    "/admin",
    "/login",
    "/dashboard",
    "/administrator",
    "/panel",
    "/wp-admin",
    "/user",
    "/config"
]

print("\nScanning for directories...\n")

for directory in directories:
    url = website + directory

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            print(f"[FOUND] {url}")
        else:
            print(f"[NOT FOUND] {url}")

    except requests.exceptions.RequestException:
        print(f"[ERROR] {url}")