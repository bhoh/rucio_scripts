import os
import glob
import json
import ROOT

# --- Configuration ---
# Set the base directory
#base_dir = "/gv0/Users/bhoh/NanoAODv15/2024/store/mc/RunIII2024Summer24NanoAODv15/TTW-WtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8"
#PD_name = "TTW-WtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8"
#sample_name = "TTW_WtoQQ_1Jets" # Used as the json filename and dictionary key
base_dir = "/gv0/Users/bhoh/NanoAODv15/2024/store/mc/RunIII2024Summer24NanoAODv15/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8"
PD_name = "TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8"
sample_name = "TTZ_ZtoQQ_1Jets" # Used as the json filename and dictionary key

# --- Initialization ---
total_nmc = 0.0
total_sumw = 0.0
file_paths = []

# Find all .root files under the given path (including subdirectories)
root_files = glob.glob(os.path.join(base_dir, "**", "*.root"), recursive=True)

print(f"Found {len(root_files)} root files. Starting calculation...")

# --- Iterate over root files and calculate ---
for fpath in root_files:
    # Convert to absolute path and store in the list
    abs_path = os.path.abspath(fpath)
    file_paths.append(abs_path)

    # Open TFile
    f = ROOT.TFile.Open(abs_path, "READ")
    if not f or f.IsZombie():
        print(f"Warning: Cannot open root file -> {abs_path}")
        continue

    # Get the 'Runs' tree
    tree = f.Get("Runs")
    if not tree:
        print(f"Warning: 'Runs' tree not found -> {abs_path}")
        f.Close()
        continue

    # Get the first entry (index 0)
    tree.GetEntry(0)

    # Read branch values and accumulate
    total_nmc += float(getattr(tree, "genEventCount"))
    total_sumw += float(getattr(tree, "genEventSumw"))

    f.Close()

print("-" * 40)
print(f"Calculation finished! nmc: {total_nmc}, sumW: {total_sumw}")
print("-" * 40)

# --- Generate JSON files ---

# 1) CommonSampleInfo.json format
common_info = {
    sample_name: {
        "isMC": 1,
        "PD": PD_name,
        "xsec": -1,
        "nmc": total_nmc,
        "sumsign": total_nmc, # Set to be the same as nmc as requested
        "sumW": total_sumw
    }
}

common_json_name = "CommonSampleInfo.json"
# Load and update the existing file if it exists, otherwise create a new one
if os.path.exists(common_json_name):
    with open(common_json_name, "r") as f1:
        try:
            existing_data = json.load(f1)
            existing_data.update(common_info)
            common_info = existing_data
        except json.JSONDecodeError:
            pass # Overwrite if the file is empty or corrupted

with open(common_json_name, "w") as f1:
    json.dump(common_info, f1, indent=4)
print(f"{common_json_name} has been saved.")


# 2) <Sample_Name>.json format
sample_info = {
    "name": sample_name,
    "isMC": 1,
    "PD": PD_name,
    "xsec": -1,
    "sumsign": total_nmc,
    "sumW": total_sumw,
    "nmc": total_nmc,
    "path": file_paths # List containing all absolute paths
}

specific_json_name = f"{sample_name}.json"
with open(specific_json_name, "w") as f2:
    json.dump(sample_info, f2, indent=4)
print(f"{specific_json_name} has been saved.")
