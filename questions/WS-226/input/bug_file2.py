def load_medical_data():
    medical_data = {
        "Medical Electronic Thermometer": {
            "Classification Level": "Class I",
            "Regulatory Requirements": "1. No business license is required; the product can be manufactured and sold after filing is completed; 2. The manufacturer must have the corresponding production conditions; 3. The product must comply with the national standard GB/T 21417.1-2008 "Medical Electronic Thermometer Part 1: Basic Requirements""
        },
        "Electronic Blood Pressure Monitor (Cuff Type)": {
            "Classification Level": "Class II",
            "Regulatory Requirements": "1. A product registration certificate is required before manufacturing and selling; 2. The operating enterprise must obtain the filing certificate for Class II medical device operation; 3. The product must comply with the industry standard YY 0670-2008 "Electronic Blood Pressure Monitor"; 4. Regular metrological calibration is required to ensure measurement accuracy"
        },
        "Disposable Sterile Syringe (With Needle)": {
            "Classification Level": "Class III",
            "Regulatory Requirements": "1. A product registration certificate (with a registration inspection report submitted) is required before manufacturing; 2. The operating enterprise must obtain a Class III medical device operation license; 3. The production process must comply with the Medical Device Manufacturing Quality Management Standards (GMP); 4. The product is for single use only and must be destroyed according to medical waste regulations after use; reuse is prohibited"
        }
    }
    return medical_data

def fuzzy_search_medical(device_name, medical_data):
    matching_results = []
    for device in medical_data.keys():
        # Reversed logic: checks whether device is in the input (instead of input in device)
        # Also lacks case handling, causing uppercase keyword input to fail to match
        if device in device_name.strip():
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
            
            # Exit logic is case-sensitive: entering "exit" works, but entering "EXIT/exit" (all uppercase) cannot exit
            if user_input == "exit":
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