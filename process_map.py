import re
import os
import xml.etree.ElementTree as ET

# ISO Alpha-2 to Continent
code_to_continent = {
    'AF': 'AS', 'AX': 'EU', 'AL': 'EU', 'DZ': 'AF', 'AS': 'OC', 'AD': 'EU', 'AO': 'AF', 'AI': 'NA', 'AQ': 'AN', 'AG': 'NA', 'AR': 'SA', 'AM': 'AS', 'AW': 'NA', 'AU': 'OC', 'AT': 'EU', 'AZ': 'AS',
    'BS': 'NA', 'BH': 'AS', 'BD': 'AS', 'BB': 'NA', 'BY': 'EU', 'BE': 'EU', 'BZ': 'NA', 'BJ': 'AF', 'BM': 'NA', 'BT': 'AS', 'BO': 'SA', 'BQ': 'NA', 'BA': 'EU', 'BW': 'AF', 'BV': 'AN', 'BR': 'SA', 'IO': 'AS', 'BN': 'AS', 'BG': 'EU', 'BF': 'AF', 'BI': 'AF',
    'KH': 'AS', 'CM': 'AF', 'CA': 'NA', 'CV': 'AF', 'KY': 'NA', 'CF': 'AF', 'TD': 'AF', 'CL': 'SA', 'CN': 'AS', 'CX': 'AS', 'CC': 'AS', 'CO': 'SA', 'KM': 'AF', 'CG': 'AF', 'CD': 'AF', 'CK': 'OC', 'CR': 'NA', 'CI': 'AF', 'HR': 'EU', 'CU': 'NA', 'CW': 'NA', 'CY': 'AS', 'CZ': 'EU',
    'DK': 'EU', 'DJ': 'AF', 'DM': 'NA', 'DO': 'NA', 'EC': 'SA', 'EG': 'AF', 'SV': 'NA', 'GQ': 'AF', 'ER': 'AF', 'EE': 'EU', 'ET': 'AF', 'FK': 'SA', 'FO': 'EU', 'FJ': 'OC', 'FI': 'EU', 'FR': 'EU', 'GF': 'SA', 'PF': 'OC', 'TF': 'AN', 'GA': 'AF', 'GM': 'AF', 'GE': 'AS', 'DE': 'EU', 'GH': 'AF', 'GI': 'EU', 'GR': 'EU', 'GL': 'NA', 'GD': 'NA', 'GP': 'NA', 'GU': 'OC', 'GT': 'NA', 'GG': 'EU', 'GN': 'AF', 'GW': 'AF', 'GY': 'SA',
    'HT': 'NA', 'HM': 'AN', 'VA': 'EU', 'HN': 'NA', 'HK': 'AS', 'HU': 'EU', 'IS': 'EU', 'IN': 'AS', 'ID': 'AS', 'IR': 'AS', 'IQ': 'AS', 'IE': 'EU', 'IM': 'EU', 'IL': 'AS', 'IT': 'EU', 'JM': 'NA', 'JP': 'AS', 'JE': 'EU', 'JO': 'AS',
    'KZ': 'AS', 'KE': 'AF', 'KI': 'OC', 'KP': 'AS', 'KR': 'AS', 'KW': 'AS', 'KG': 'AS', 'LA': 'AS', 'LV': 'EU', 'LB': 'AS', 'LS': 'AF', 'LR': 'AF', 'LY': 'AF', 'LI': 'EU', 'LT': 'EU', 'LU': 'EU', 'MO': 'AS', 'MK': 'EU', 'MG': 'AF', 'MW': 'AF', 'MY': 'AS', 'MV': 'AS', 'ML': 'AF', 'MT': 'EU', 'MH': 'OC', 'MQ': 'NA', 'MR': 'AF', 'MU': 'AF', 'YT': 'AF', 'MX': 'NA', 'FM': 'OC', 'MD': 'EU', 'MC': 'EU', 'MN': 'AS', 'ME': 'EU', 'MS': 'NA', 'MA': 'AF', 'MZ': 'AF', 'MM': 'AS',
    'NA': 'AF', 'NR': 'OC', 'NP': 'AS', 'NL': 'EU', 'NC': 'OC', 'NZ': 'OC', 'NI': 'NA', 'NE': 'AF', 'NG': 'AF', 'NU': 'OC', 'NF': 'OC', 'MP': 'OC', 'NO': 'EU', 'OM': 'AS', 'PK': 'AS', 'PW': 'OC', 'PS': 'AS', 'PA': 'NA', 'PG': 'OC', 'PY': 'SA', 'PE': 'SA', 'PH': 'AS', 'PN': 'OC', 'PL': 'EU', 'PT': 'EU', 'PR': 'NA',
    'QA': 'AS', 'RE': 'AF', 'RO': 'EU', 'RU': 'EU', 'RW': 'AF', 'BL': 'NA', 'SH': 'AF', 'KN': 'NA', 'LC': 'NA', 'MF': 'NA', 'PM': 'NA', 'VC': 'NA', 'WS': 'OC', 'SM': 'EU', 'ST': 'AF', 'SA': 'AS', 'SN': 'AF', 'RS': 'EU', 'SC': 'AF', 'SL': 'AF', 'SG': 'AS', 'SX': 'NA', 'SK': 'EU', 'SI': 'EU', 'SB': 'OC', 'SO': 'AF', 'ZA': 'AF', 'GS': 'AN', 'SS': 'AF', 'ES': 'EU', 'LK': 'AS', 'SD': 'AF', 'SR': 'SA', 'SJ': 'EU', 'SZ': 'AF', 'SE': 'EU', 'CH': 'EU', 'SY': 'AS',
    'TW': 'AS', 'TJ': 'AS', 'TZ': 'AF', 'TH': 'AS', 'TL': 'AS', 'TG': 'AF', 'TK': 'OC', 'TO': 'OC', 'TT': 'NA', 'TN': 'AF', 'TR': 'AS', 'TM': 'AS', 'TC': 'NA', 'TV': 'OC', 'UG': 'AF', 'UA': 'EU', 'AE': 'AS', 'GB': 'EU', 'US': 'NA', 'UM': 'OC', 'UY': 'SA', 'UZ': 'AS', 'VU': 'OC', 'VE': 'SA', 'VN': 'AS', 'VG': 'NA', 'VI': 'NA', 'WF': 'OC', 'EH': 'AF', 'YE': 'AS', 'ZM': 'AF', 'ZW': 'AF',
    'XK': 'EU', 'BQBO': 'NA', 'BQSE': 'NA', 'BQSA': 'NA'
}

# Name to Continent (fallback)
name_to_continent = {
    "Afghanistan": "AS", "Albania": "EU", "Algeria": "AF", "Andorra": "EU", "Angola": "AF", "Antigua and Barbuda": "NA", "Argentina": "SA", "Armenia": "AS", "Australia": "OC", "Austria": "EU", "Azerbaijan": "AS",
    "Bahamas": "NA", "Bahrain": "AS", "Bangladesh": "AS", "Barbados": "NA", "Belarus": "EU", "Belgium": "EU", "Belize": "NA", "Benin": "AF", "Bhutan": "AS", "Bolivia": "SA", "Bosnia and Herzegovina": "EU", "Botswana": "AF", "Brazil": "SA", "Brunei": "AS", "Brunei Darussalam": "AS", "Bulgaria": "EU", "Burkina Faso": "AF", "Burundi": "AF",
    "Cabo Verde": "AF", "Cambodia": "AS", "Cameroon": "AF", "Canada": "NA", "Central African Republic": "AF", "Chad": "AF", "Chile": "SA", "China": "AS", "Colombia": "SA", "Comoros": "AF", "Congo": "AF", "Democratic Republic of the Congo": "AF", "Republic of Congo": "AF", "Costa Rica": "NA", "Croatia": "EU", "Cuba": "NA", "Cyprus": "AS", "Czech Republic": "EU", "Czechia": "EU",
    "Denmark": "EU", "Djibouti": "AF", "Dominica": "NA", "Dominican Republic": "NA",
    "East Timor": "AS", "Ecuador": "SA", "Egypt": "AF", "El Salvador": "NA", "Equatorial Guinea": "AF", "Eritrea": "AF", "Estonia": "EU", "Eswatini": "AF", "Swaziland": "AF", "Ethiopia": "AF",
    "Fiji": "OC", "Finland": "EU", "France": "EU",
    "Gabon": "AF", "Gambia": "AF", "The Gambia": "AF", "Georgia": "AS", "Germany": "EU", "Ghana": "AF", "Greece": "EU", "Grenada": "NA", "Guatemala": "NA", "Guinea": "AF", "Guinea-Bissau": "AF", "Guyana": "SA",
    "Haiti": "NA", "Honduras": "NA", "Hungary": "EU",
    "Iceland": "EU", "India": "AS", "Indonesia": "AS", "Iran": "AS", "Iraq": "AS", "Ireland": "EU", "Israel": "AS", "Italy": "EU", "Ivory Coast": "AF", "Côte d'Ivoire": "AF",
    "Jamaica": "NA", "Japan": "AS", "Jordan": "AS",
    "Kazakhstan": "AS", "Kenya": "AF", "Kiribati": "OC", "Korea, North": "AS", "Dem. Rep. Korea": "AS", "Korea, South": "AS", "Republic of Korea": "AS", "Kosovo": "EU", "Kuwait": "AS", "Kyrgyzstan": "AS",
    "Laos": "AS", "Lao PDR": "AS", "Latvia": "EU", "Lebanon": "AS", "Lesotho": "AF", "Liberia": "AF", "Libya": "AF", "Liechtenstein": "EU", "Lithuania": "EU", "Luxembourg": "EU",
    "Madagascar": "AF", "Malawi": "AF", "Malaysia": "AS", "Maldives": "AS", "Mali": "AF", "Malta": "EU", "Marshall Islands": "OC", "Mauritania": "AF", "Mauritius": "AF", "Mexico": "NA", "Micronesia": "OC", "Moldova": "EU", "Monaco": "EU", "Mongolia": "AS", "Montenegro": "EU", "Morocco": "AF", "Mozambique": "AF", "Myanmar": "AS",
    "Namibia": "AF", "Nauru": "OC", "Nepal": "AS", "Netherlands": "EU", "New Zealand": "OC", "Nicaragua": "NA", "Niger": "AF", "Nigeria": "AF", "North Macedonia": "EU", "Macedonia": "EU", "Norway": "EU",
    "Oman": "AS",
    "Pakistan": "AS", "Palau": "OC", "Palestine": "AS", "Panama": "NA", "Papua New Guinea": "OC", "Paraguay": "SA", "Peru": "SA", "Philippines": "AS", "Poland": "EU", "Portugal": "EU",
    "Qatar": "AS",
    "Romania": "EU", "Russia": "EU", "Russian Federation": "EU", "Rwanda": "AF",
    "Saint Kitts and Nevis": "NA", "Saint Lucia": "NA", "Saint Vincent and the Grenadines": "NA", "Samoa": "OC", "San Marino": "EU", "Sao Tome and Principe": "AF", "São Tomé and Principe": "AF", "Saudi Arabia": "AS", "Senegal": "AF", "Serbia": "EU", "Seychelles": "AF", "Sierra Leone": "AF", "Singapore": "AS", "Slovakia": "EU", "Slovenia": "EU", "Solomon Islands": "OC", "Somalia": "AF", "South Africa": "AF", "South Sudan": "AF", "Spain": "EU", "Sri Lanka": "AS", "Sudan": "AF", "Suriname": "SA", "Sweden": "EU", "Switzerland": "EU", "Syria": "AS",
    "Taiwan": "AS", "Tajikistan": "AS", "Tanzania": "AF", "Thailand": "AS", "Timor-Leste": "AS", "Togo": "AF", "Tonga": "OC", "Trinidad and Tobago": "NA", "Tunisia": "AF", "Turkey": "AS", "Turkmenistan": "AS", "Tuvalu": "OC",
    "Uganda": "AF", "Ukraine": "EU", "United Arab Emirates": "AS", "United Kingdom": "EU", "Great Britain": "EU", "United States": "NA", "United States of America": "NA", "USA": "NA", "Uruguay": "SA", "Uzbekistan": "AS",
    "Vanuatu": "OC", "Vatican City": "EU", "Venezuela": "SA", "Vietnam": "AS",
    "Yemen": "AS",
    "Zambia": "AF", "Zimbabwe": "AF",
    "Cape Verde": "AF", "Faeroe Islands": "EU",
    "Greenland": "NA", "Puerto Rico": "NA", "French Guiana": "SA", "Hong Kong": "AS", "Macau": "AS", "Guam": "OC", "American Samoa": "OC", "Aruba": "NA", "Bermuda": "NA", "Cayman Islands": "NA", "New Caledonia": "OC", "French Polynesia": "OC", "Mayotte": "AF", "Reunion": "AF", "Western Sahara": "AF", "Antarctica": "AN",
    "Canary Islands": "AF", "Canary Islands (Spain)": "AF", "Faroe Islands": "EU", "Falkland Islands": "SA", "Guadeloupe": "NA", "Martinique": "NA", "Curacao": "NA", "Curaçao": "NA", "Sint Maarten": "NA", "Saint-Martin": "NA", "Turks and Caicos Islands": "NA", "British Virgin Islands": "NA", "United States Virgin Islands": "NA"
}

continent_map = {
    'NA': {'id': 'north-america', 'class': 'fill-map-na'},
    'SA': {'id': 'south-america', 'class': 'fill-map-sa'},
    'EU': {'id': 'europe', 'class': 'fill-map-eu'},
    'AF': {'id': 'africa', 'class': 'fill-map-af'},
    'AS': {'id': 'asia', 'class': 'fill-map-as'},
    'OC': {'id': 'australia', 'class': 'fill-map-au'},
    'AN': {'id': 'antarctica', 'class': 'fill-map-an'},
}

svg_path = r'c:\Users\hitdb\Documents\A\College\Python\Animal_project\encyclopedia\templates\encyclopedia\images\world.svg'
output_path = r'c:\Users\hitdb\Documents\A\College\Python\Animal_project\encyclopedia\templates\encyclopedia\includes\world_map.html'

def process():
    try:
        with open(svg_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Simple XML parsing ignoring namespaces
        content_clean = re.sub(r'\sxmlns="[^"]+"', '', content, count=1)
        root = ET.fromstring(content_clean)
        
        viewBox = root.get('viewBox', '0 0 2000 857')
        html = f'<svg class="w-full h-auto drop-shadow-md dark:drop-shadow-[0_4px_6px_rgba(255,255,255,0.05)]" viewBox="{viewBox}" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">\n'
        
        groups = {k: [] for k in continent_map.keys()}
        others = []
        
        processed_count = 0
        
        for elem in root.iter('path'):
            d = elem.get('d')
            p_id = elem.get('id', '')
            p_class = elem.get('class', '')
            p_name = elem.get('name', '')
            
            # Determine Continent
            cont = None
            
            # 1. Try ID
            if p_id and p_id.upper() in code_to_continent:
                cont = code_to_continent[p_id.upper()]
            
            # 2. Try Class
            if not cont and p_class:
                if p_class in name_to_continent:
                    cont = name_to_continent[p_class]
            
            # 3. Try Name
            if not cont and p_name:
                if p_name in name_to_continent:
                    cont = name_to_continent[p_name]
                    
            # 4. Fallback: try cleaned class/name (remove suffixes like (Spain))
            if not cont and p_class:
                clean_cls = p_class.split('(')[0].strip()
                if clean_cls in name_to_continent:
                    cont = name_to_continent[clean_cls]
                    
            if not cont:
                others.append(f"{p_id} | {p_class} | {p_name}")
                continue
            
            # Add to group
            # Sanitize attributes
            final_id = p_id if p_id else p_class if p_class else p_name.replace(' ', '_')
            if not final_id: final_id = "path_" + str(processed_count)
            
            final_name = p_name if p_name else p_class if p_class else final_id
            
            path_str = f'<path d="{d}" name="{final_name}" id="{final_id}"></path>'
            if cont in groups:
                groups[cont].append(path_str)
                processed_count += 1
            else:
                others.append(f"Mapped to unknown continent code: {cont}")

        # Generate Output
        order = ['NA', 'SA', 'EU', 'AF', 'AS', 'OC', 'AN']
        
        for code in order:
            if groups[code]:
                info = continent_map[code]
                html += f'    <g class="continent group {info["class"]} transition-colors duration-300" id="{info["id"]}">\n'
                for p in groups[code]:
                    html += f'        {p}\n'
                html += '    </g>\n'
                
        html += '</svg>'
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)
            
        print(f"Success! Generated to {output_path}")
        print(f"Paths processed: {processed_count}")
        print(f"Unmapped paths: {len(others)}")
        if others:
            print("Unmapped (sample):")
            for o in others[:10]:
                print(o)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    process()
