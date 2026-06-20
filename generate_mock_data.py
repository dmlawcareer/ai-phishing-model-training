import csv
from feature_engineering import extract_features

def create_mock_dataset(output_path="phishing.csv"):
    print("[*] Preparing raw sample URLs...")
    
    # Base core samples
    base_samples = [
        ("http://login.verify-secure-bank-update.free-web-host.com/login.php?id=382", 1),
        ("http://paypal-security-update-alert.com/signin", 1),
        ("https://amaz0n-login-verification-portal.net/account", 1),
        ("http://chase-bank-verify-identity.support-login.com/", 1),
        ("http://192.168.1.50/secure/login/bankofamerica/index.html", 1),
        ("https://www.google.com", 0),
        ("https://github.com/features", 0),
        ("https://www.wikipedia.org/wiki/Main_Page", 0),
        ("https://www.amazon.com/your-account", 0),
        ("https://www.microsoft.com/en-us/store", 0)
    ]
    
    # Programmatically expand our dataset to 100 entries so cv=5 works smoothly
    expanded_samples = []
    for i in range(10):  # Loop 10 times to get 100 total rows
        for url, label in base_samples:
            # We add a slight variation to the URL query strings so they aren't identical duplicates
            modified_url = f"{url}?v={i}" if "?" not in url else f"{url}&v={i}"
            expanded_samples.append((modified_url, label))
    
    first_features = extract_features(expanded_samples[0][0])
    headers = list(first_features.keys()) + ["label"]
    
    print(f"[+] Generating 100 total forensic records into {output_path}...")
    
    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        
        for url, label in expanded_samples:
            features_dict = extract_features(url)
            features_dict["label"] = label
            writer.writerow(features_dict)
            
    print(f"[+] Dataset scaling complete. Ready for high-fold execution.")

if __name__ == "__main__":
    create_mock_dataset()
