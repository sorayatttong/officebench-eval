def load_medical_data():
    # The device name contains a full-width space, causing half-width space input to fail to match
    medical_data = {
        "Medical Electronic Thermometer　": {  # Full-width space
            "Classification Level": "Class I",
            "Regulatory Requirements": "1. No business license is required; the product can be manufactured and sold after filing is completed; 2. The manufacturer must have the corresponding production conditions; 3. The product must comply with the national standard GB/T 21417.1-2008 "Medical Electronic Thermometer Part 1: Basic Requirements""
        },
        "Electronic Blood Pressure Monitor (Cuff Type)": {
            "Classification Level": "Class II",
            "Regulatory Requirements": "1. A product registration certificate is required before manufacturing and selling; 2. The operating enterprise must obtain the filing certificate for Class II medical device operation; 3. The product must comply with the industry standard YY 0670-2008 "Electronic Blood Pressure Monitor"; 4. Regular metrological calibration is required to ensure measurement accuracy"
        },
        "Medical Surgical Mask": {
            "Classification Level": "Class II",
            "Regulatory Requirements": "1. A product registration certificate is required, and operation must be filed; 2. The product must comply with the national standard YY 0469-2011 "Medical Surgical Mask", with filtration efficiency >=95% and total bacterial colony count <=20 CFU/g; 3. The production process must control microbial contamination in the workshop, and the packaging must indicate the production date, expiration date, and batch number; 4. It must be worn correctly during use, covering the mouth, nose, and jaw, and used for no more than 4 hours"
        }
    }
    return medical_data

def fuzzy_search_medical(device_name, medical_data):
    matching_results = []
    # Incorrectly iterates over values instead of keys
    for device in medical_data.values():
        if device_name.strip() in device:
            matching_results.append({
                "Device Name": device,
                "Classification Level": medical_data[device]["Classification Level"],
                "Regulatory Requirements": medical_data[device]["Regulatory Requirements"]
            })
    return matching_results

def main():
    print("=" * 60)
    print("          Medical Device Classification Level and Regulatory Requirement Query Program          ")
    print("Instructions: 1. Supports fuzzy search (for example, entering "thermometer" can match related devices);")
    print("      2. Enter "exit" to close the program;")
    print("=" * 60)
    
    medical_data = load_medical_data()
    
    while True:
        try:
            user_input = input("\nPlease enter the medical device name: ").strip()
            
            if user_input.lower() == "exit":
                print("The program has been closed. Thank you for using it!")
                break
            
            if not user_input:
                print("⚠️  Error: Please enter a valid medical device name (cannot be empty)")
                continue
            
            results = fuzzy_search_medical(user_input, medical_data)
            if results:
                print(f"\n✅ Found {len(results)} matching devices:")
                for idx, result in enumerate(results, 1):
                    print(f"\n{idx}. Device Name: {result['Device Name']}")
                    print(f"   Classification Level: {result['Classification Level']}")
                    print(f"   Regulatory Requirements: {result['Regulatory Requirements']}")
            else:
                print(f"\n❌ No medical device containing "{user_input}" was found")
        except Exception as e:
            print(f"\n⚠️  Program runtime exception: {str(e)}")

if __name__ == "__main__":
    main()