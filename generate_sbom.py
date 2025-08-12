#!/usr/bin/env python3
"""
Script to generate CycloneDX SBOM from Conan dependencies and convert PURLs
"""

import json
import subprocess
import sys
from datetime import datetime, timezone
import uuid

def get_conan_dependencies():
    """Get dependency information from conan.lock file"""
    try:
        with open('conan.lock', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("conan.lock file not found. Run 'conan lock create .' first.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing conan.lock: {e}")
        return None

def create_cyclonedx_sbom(conan_data):
    """Create a CycloneDX SBOM from conan dependency data"""
    
    # Extract dependencies from conan lock file
    components = []
    
    if 'requires' in conan_data:
        for requirement in conan_data['requires']:
            # Parse requirement string like "fmt/10.2.1#658771bb858b77f380be2ebb22c338e9%1735899167.615"
            ref_part = requirement.split('#')[0]  # Remove revision hash
            if '/' in ref_part:
                name, version = ref_part.split('/', 1)
                
                # Create component with pkg:generic PURL (as you mentioned works with Snyk)
                component = {
                    "type": "library",
                    "bom-ref": f"pkg:generic/{name}@{version}",
                    "name": name,
                    "version": version,
                    "purl": f"pkg:generic/{name}@{version}",
                    "scope": "required"
                }
                
                components.append(component)
    
    # Create the SBOM structure
    sbom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.3",
        "serialNumber": f"urn:uuid:{uuid.uuid4()}",
        "version": 1,
        "metadata": {
            "timestamp": datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
            "tools": [
                {
                    "vendor": "Custom",
                    "name": "conan-sbom-generator",
                    "version": "1.0.0"
                }
            ],
            "component": {
                "type": "application",
                "name": "conan-sbom-example",
                "version": "1.0.0",
                "purl": "pkg:generic/conan-sbom-example@1.0.0"
            }
        },
        "components": components
    }
    
    return sbom

def main():
    print("Generating SBOM from Conan dependencies...")
    
    # Get conan dependency information
    conan_data = get_conan_dependencies()
    if not conan_data:
        print("Failed to get conan dependencies")
        sys.exit(1)
    
    # Create SBOM
    sbom = create_cyclonedx_sbom(conan_data)
    
    # Write SBOM to file
    output_file = "sbom.json"
    with open(output_file, 'w') as f:
        json.dump(sbom, f, indent=2)
    
    print(f"SBOM generated successfully: {output_file}")
    print(f"Found {len(sbom['components'])} dependencies")
    
    # Show the components
    for component in sbom['components']:
        print(f"  - {component['name']}@{component['version']} (PURL: {component['purl']})")

if __name__ == "__main__":
    main()
