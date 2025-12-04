import re
import requests
import json
import pyperclip

# Simple function to extract URLs and save as array
def extract_urls_from_html(html_content):
    """Extract URLs from HTML content"""
    chapter_urls = re.findall(r'value="(https://noveldrama.org/noveldrama/the-legendary-man/[^"]+)"', html_content)
    return chapter_urls  # Reverse the order

def copy_to_clipboard(urls, series_name="The Legendary Man"):
    """Copy URLs as JSON to clipboard"""
    data = {
        "series_name": series_name,
        "chapter_links": urls
    }
    
    json_string = json.dumps(data, indent=2)
    pyperclip.copy(json_string)
    print(f"Copied {len(urls)} chapter URLs to clipboard in JSON format")
    print("JSON format:")
    print(json_string)

def save_as_array(urls, filename='urls.txt'):
    """Save URLs as Python array in text file"""
    with open(filename, 'w') as f:
        f.write("chapter_urls = [\n")
        for i, url in enumerate(urls):
            if i == len(urls) - 1:  # Last item
                f.write(f'    "{url}"\n')
            else:
                f.write(f'    "{url}",\n')
        f.write("]\n")
    print(f"Saved {len(urls)} URLs to {filename}")

def fetch_from_url(url):
    """Get HTML content from URL"""
    response = requests.get(url)
    return response.text

# Paste the HTML response as a string (truncated for brevity)
html_response = """<html>

<head></head>

<body>
    <select class="btn btn-success form-control chr-jump">
    <option  chapter-id="the-legendary-man-novel-chapter-1" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-1?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 1
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-2" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-2">
                                 
    The Legendary Man Novel Chapter 2
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-3" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-3">
                                 
    The Legendary Man Novel Chapter 3
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-4" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-4">
                                 
    The Legendary Man Novel Chapter 4
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-5" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-5">
                                 
    The Legendary Man Novel Chapter 5
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-6" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-6">
                                 
    The Legendary Man Novel Chapter 6
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-7" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-7?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 7
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-8" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-8?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 8
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-9" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-9?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 9
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-10" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-10?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 10
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-11" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-11?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 11
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-12" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-12">
                                 
    The Legendary Man Novel Chapter 12
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-13" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-13?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 13
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-14" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-14">
                                 
    The Legendary Man Novel Chapter 14
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-15" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-15">
                                 
    The Legendary Man Novel Chapter 15
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-16" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-16?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 16
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-17" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-17">
                                 
    The Legendary Man Novel Chapter 17
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-18" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-18">
                                 
    The Legendary Man Novel Chapter 18
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-19" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-19">
                                 
    The Legendary Man Novel Chapter 19
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-20" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-20">
                                 
    The Legendary Man Novel Chapter 20
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-21" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-21?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 21
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-22" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-22?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 22
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-23" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-23?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 23
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-24" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-24">
                                 
    The Legendary Man Novel Chapter 24
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-25" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-25?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 25
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-26" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-26?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 26
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-27" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-27?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 27
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-28" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-28?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 28
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-29" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-29?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 29
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-30" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-30?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 30
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-31" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-31?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 31
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-32" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-32?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 32
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-33" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-33?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 33
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-34" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-34?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 34
    
    </option>
    <option  chapter-id="the-legendary-man-novel-chapter-35" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-35?subsite&#x3D;1">
                                 
    The Legendary Man Novel Chapter 35
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-36" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-36?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 36
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-37" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-37">
                                 
    The Legendary Man Chapter 37
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-38" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-38">
                                 
    The Legendary Man Chapter 38
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-39" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-39">
                                 
    The Legendary Man Chapter 39
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-40" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-40">
                                 
    The Legendary Man Chapter 40
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-41" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-41?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 41
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-42" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-42?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 42
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-43" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-43?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 43
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-44" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-44?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 44
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-45" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-45">
                                 
    The Legendary Man Chapter 45
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-46" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-46">
                                 
    The Legendary Man Chapter 46
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-47" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-47">
                                 
    The Legendary Man Chapter 47
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-48" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-48">
                                 
    The Legendary Man Chapter 48
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-49" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-49">
                                 
    The Legendary Man Chapter 49
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-50" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-50?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 50
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-51" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-51?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 51
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-52" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-52">
                                 
    The Legendary Man Chapter 52
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-53" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-53?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 53
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-54" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-54">
                                 
    The Legendary Man Chapter 54
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-55" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-55?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 55
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-56" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-56">
                                 
    The Legendary Man Chapter 56
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-57" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-57">
                                 
    The Legendary Man Chapter 57
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-58" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-58">
                                 
    The Legendary Man Chapter 58
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-59" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-59">
                                 
    The Legendary Man Chapter 59
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-60" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-60?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 60
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-61" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-61?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 61
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-62" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-62?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 62
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-63" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-63?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 63
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-64" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-64">
                                 
    The Legendary Man Chapter 64
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-65" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-65?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 65
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-66" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-66">
                                 
    The Legendary Man Chapter 66
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-67" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-67">
                                 
    The Legendary Man Chapter 67
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-68" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-68">
                                 
    The Legendary Man Chapter 68
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-69" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-69">
                                 
    The Legendary Man Chapter 69
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-70" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-70">
                                 
    The Legendary Man Chapter 70
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-71" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-71">
                                 
    The Legendary Man Chapter 71
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-72" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-72">
                                 
    The Legendary Man Chapter 72
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-73-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-73-read-online">
                                 
    The Legendary Man Chapter 73 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-74-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-74-read-online">
                                 
    The Legendary Man Chapter 74 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-75-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-75-read-online">
                                 
    The Legendary Man Chapter 75 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-76-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-76-read-online">
                                 
    The Legendary Man Chapter 76 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-77-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-77-read-online">
                                 
    The Legendary Man Chapter 77 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-78-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-78-read-online">
                                 
    The Legendary Man Chapter 78 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-79-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-79-read-online">
                                 
    The Legendary Man Chapter 79 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-80-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-80-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 80 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-81-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-81-read-online">
                                 
    The Legendary Man Chapter 81 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-82-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-82-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 82 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-83-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-83-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 83 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-84-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-84-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 84 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-85-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-85-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 85 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-86-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-86-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 86 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-87-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-87-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 87 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-88-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-88-read-online">
                                 
    The Legendary Man Chapter 88 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-89-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-89-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 89 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-90-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-90-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 90 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-91-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-91-read-online">
                                 
    The Legendary Man Chapter 91 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-92-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-92-read-online">
                                 
    The Legendary Man Chapter 92 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-93-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-93-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 93 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-94-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-94-read-online">
                                 
    The Legendary Man Chapter 94 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-95-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-95-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 95 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-96-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-96-read-online">
                                 
    The Legendary Man Chapter 96 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-97-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-97-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 97 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-98-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-98-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 98 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-99-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-99-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 99 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-100-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-100-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 100 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-101-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-101-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 101 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-102-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-102-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 102 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-103-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-103-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 103 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-104-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-104-read-online">
                                 
    The Legendary Man Chapter 104 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-105-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-105-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 105 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-106-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-106-read-online">
                                 
    The Legendary Man Chapter 106 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-107-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-107-read-online">
                                 
    The Legendary Man Chapter 107 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-108-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-108-read-online">
                                 
    The Legendary Man Chapter 108 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-109-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-109-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 109 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-110-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-110-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 110 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-111-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-111-read-online">
                                 
    The Legendary Man Chapter 111 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-112-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-112-read-online">
                                 
    The Legendary Man Chapter 112 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-113-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-113-read-online">
                                 
    The Legendary Man Chapter 113 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-114-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-114-read-online">
                                 
    The Legendary Man Chapter 114 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-115-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-115-read-online">
                                 
    The Legendary Man Chapter 115 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-116-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-116-read-online">
                                 
    The Legendary Man Chapter 116 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-117-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-117-read-online">
                                 
    The Legendary Man Chapter 117 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-118-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-118-read-online">
                                 
    The Legendary Man Chapter 118 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-119-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-119-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 119 Read Online
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-120-read-online" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-120-read-online?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 120 Read Online
    
    </option>
    <option  chapter-id="chapter-121" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-121">
                                 
    Chapter 121
    
    </option>
    <option  chapter-id="chapter-122" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-122?subsite&#x3D;1">
                                 
    Chapter 122
    
    </option>
    <option  chapter-id="chapter-123" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-123?subsite&#x3D;1">
                                 
    Chapter 123
    
    </option>
    <option  chapter-id="chapter-124" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-124?subsite&#x3D;1">
                                 
    Chapter 124
    
    </option>
    <option  chapter-id="chapter-125" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-125">
                                 
    Chapter 125
    
    </option>
    <option  chapter-id="chapter-126" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-126">
                                 
    Chapter 126
    
    </option>
    <option  chapter-id="chapter-127" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-127">
                                 
    Chapter 127
    
    </option>
    <option  chapter-id="chapter-128" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-128">
                                 
    Chapter 128
    
    </option>
    <option  chapter-id="chapter-129" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-129?subsite&#x3D;1">
                                 
    Chapter 129
    
    </option>
    <option  chapter-id="chapter-130" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-130?subsite&#x3D;1">
                                 
    Chapter 130
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-131" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-131?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 131
    
    </option>
    <option  chapter-id="chapter-132" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-132?subsite&#x3D;1">
                                 
    Chapter 132
    
    </option>
    <option  chapter-id="chapter-133" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-133?subsite&#x3D;1">
                                 
    Chapter 133
    
    </option>
    <option  chapter-id="chapter-134" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-134">
                                 
    Chapter 134
    
    </option>
    <option  chapter-id="chapter-135" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-135?subsite&#x3D;1">
                                 
    Chapter 135
    
    </option>
    <option  chapter-id="chapter-136" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-136">
                                 
    Chapter 136
    
    </option>
    <option  chapter-id="chapter-137" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-137?subsite&#x3D;1">
                                 
    Chapter 137
    
    </option>
    <option  chapter-id="chapter-138" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-138?subsite&#x3D;1">
                                 
    Chapter 138
    
    </option>
    <option  chapter-id="chapter-139" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-139?subsite&#x3D;1">
                                 
    Chapter 139
    
    </option>
    <option  chapter-id="chapter-140" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-140">
                                 
    Chapter 140
    
    </option>
    <option  chapter-id="chapter-141" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-141?subsite&#x3D;1">
                                 
    Chapter 141
    
    </option>
    <option  chapter-id="chapter-142" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-142?subsite&#x3D;1">
                                 
    Chapter 142
    
    </option>
    <option  chapter-id="chapter-143" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-143?subsite&#x3D;1">
                                 
    Chapter 143
    
    </option>
    <option  chapter-id="chapter-144" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-144?subsite&#x3D;1">
                                 
    Chapter 144
    
    </option>
    <option  chapter-id="chapter-145" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-145">
                                 
    Chapter 145
    
    </option>
    <option  chapter-id="chapter-146" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-146?subsite&#x3D;1">
                                 
    Chapter 146
    
    </option>
    <option  chapter-id="chapter-147" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-147?subsite&#x3D;1">
                                 
    Chapter 147
    
    </option>
    <option  chapter-id="chapter-148" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-148">
                                 
    Chapter 148
    
    </option>
    <option  chapter-id="chapter-149" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-149">
                                 
    Chapter 149
    
    </option>
    <option  chapter-id="chapter-150" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-150">
                                 
    Chapter 150
    
    </option>
    <option  chapter-id="chapter-151" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-151">
                                 
    Chapter 151
    
    </option>
    <option  chapter-id="chapter-152" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-152?subsite&#x3D;1">
                                 
    Chapter 152
    
    </option>
    <option  chapter-id="chapter-153" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-153">
                                 
    Chapter 153
    
    </option>
    <option  chapter-id="chapter-154" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-154?subsite&#x3D;1">
                                 
    Chapter 154
    
    </option>
    <option  chapter-id="chapter-155" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-155">
                                 
    Chapter 155
    
    </option>
    <option  chapter-id="chapter-156" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-156">
                                 
    Chapter 156
    
    </option>
    <option  chapter-id="chapter-157" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-157">
                                 
    Chapter 157
    
    </option>
    <option  chapter-id="chapter-158" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-158">
                                 
    Chapter 158
    
    </option>
    <option  chapter-id="chapter-159" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-159?subsite&#x3D;1">
                                 
    Chapter 159
    
    </option>
    <option  chapter-id="chapter-160" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-160">
                                 
    Chapter 160
    
    </option>
    <option  chapter-id="chapter-161" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-161?subsite&#x3D;1">
                                 
    Chapter 161
    
    </option>
    <option  chapter-id="chapter-162" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-162?subsite&#x3D;1">
                                 
    Chapter 162
    
    </option>
    <option  chapter-id="chapter-163" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-163?subsite&#x3D;1">
                                 
    Chapter 163
    
    </option>
    <option  chapter-id="chapter-164" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-164">
                                 
    Chapter 164
    
    </option>
    <option  chapter-id="chapter-165" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-165">
                                 
    Chapter 165
    
    </option>
    <option  chapter-id="chapter-166" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-166">
                                 
    Chapter 166
    
    </option>
    <option  chapter-id="chapter-167" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-167">
                                 
    Chapter 167
    
    </option>
    <option  chapter-id="chapter-168" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-168">
                                 
    Chapter 168
    
    </option>
    <option  chapter-id="chapter-169" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-169?subsite&#x3D;1">
                                 
    Chapter 169
    
    </option>
    <option  chapter-id="chapter-170" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-170?subsite&#x3D;1">
                                 
    Chapter 170
    
    </option>
    <option  chapter-id="chapter-171" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-171?subsite&#x3D;1">
                                 
    Chapter 171
    
    </option>
    <option  chapter-id="chapter-172" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-172?subsite&#x3D;1">
                                 
    Chapter 172
    
    </option>
    <option  chapter-id="chapter-173" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-173">
                                 
    Chapter 173
    
    </option>
    <option  chapter-id="chapter-174" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-174">
                                 
    Chapter 174
    
    </option>
    <option  chapter-id="chapter-175" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-175">
                                 
    Chapter 175
    
    </option>
    <option  chapter-id="chapter-176" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-176">
                                 
    Chapter 176
    
    </option>
    <option  chapter-id="chapter-177" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-177?subsite&#x3D;1">
                                 
    Chapter 177
    
    </option>
    <option  chapter-id="chapter-178" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-178">
                                 
    Chapter 178
    
    </option>
    <option  chapter-id="chapter-179" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-179">
                                 
    Chapter 179
    
    </option>
    <option  chapter-id="chapter-180" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-180">
                                 
    Chapter 180
    
    </option>
    <option  chapter-id="chapter-181" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-181?subsite&#x3D;1">
                                 
    Chapter 181
    
    </option>
    <option  chapter-id="chapter-182" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-182">
                                 
    Chapter 182
    
    </option>
    <option  chapter-id="chapter-183" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-183">
                                 
    Chapter 183
    
    </option>
    <option  chapter-id="chapter-184" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-184?subsite&#x3D;1">
                                 
    Chapter 184
    
    </option>
    <option  chapter-id="chapter-185" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-185?subsite&#x3D;1">
                                 
    Chapter 185
    
    </option>
    <option  chapter-id="chapter-186" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-186?subsite&#x3D;1">
                                 
    Chapter 186
    
    </option>
    <option  chapter-id="chapter-187" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-187?subsite&#x3D;1">
                                 
    Chapter 187
    
    </option>
    <option  chapter-id="chapter-188" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-188?subsite&#x3D;1">
                                 
    Chapter 188
    
    </option>
    <option  chapter-id="chapter-189" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-189?subsite&#x3D;1">
                                 
    Chapter 189
    
    </option>
    <option  chapter-id="chapter-190" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-190">
                                 
    Chapter 190
    
    </option>
    <option  chapter-id="chapter-191" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-191">
                                 
    Chapter 191
    
    </option>
    <option  chapter-id="chapter-192" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-192">
                                 
    Chapter 192
    
    </option>
    <option  chapter-id="chapter-193" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-193?subsite&#x3D;1">
                                 
    Chapter 193
    
    </option>
    <option  chapter-id="chapter-194" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-194">
                                 
    Chapter 194
    
    </option>
    <option  chapter-id="chapter-195" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-195?subsite&#x3D;1">
                                 
    Chapter 195
    
    </option>
    <option  chapter-id="chapter-196" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-196?subsite&#x3D;1">
                                 
    Chapter 196
    
    </option>
    <option  chapter-id="chapter-197" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-197?subsite&#x3D;1">
                                 
    Chapter 197
    
    </option>
    <option  chapter-id="chapter-198" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-198">
                                 
    Chapter 198
    
    </option>
    <option  chapter-id="chapter-199" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-199?subsite&#x3D;1">
                                 
    Chapter 199
    
    </option>
    <option  chapter-id="chapter-200" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-200">
                                 
    Chapter 200
    
    </option>
    <option  chapter-id="chapter-201" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-201">
                                 
    Chapter 201
    
    </option>
    <option  chapter-id="chapter-202" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-202?subsite&#x3D;1">
                                 
    Chapter 202
    
    </option>
    <option  chapter-id="chapter-203" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-203">
                                 
    Chapter 203
    
    </option>
    <option  chapter-id="chapter-204" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-204?subsite&#x3D;1">
                                 
    Chapter 204
    
    </option>
    <option  chapter-id="chapter-205" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-205">
                                 
    Chapter 205
    
    </option>
    <option  chapter-id="chapter-206" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-206">
                                 
    Chapter 206
    
    </option>
    <option  chapter-id="chapter-207" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-207?subsite&#x3D;1">
                                 
    Chapter 207
    
    </option>
    <option  chapter-id="chapter-208" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-208?subsite&#x3D;1">
                                 
    Chapter 208
    
    </option>
    <option  chapter-id="chapter-209" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-209">
                                 
    Chapter 209
    
    </option>
    <option  chapter-id="chapter-210" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-210?subsite&#x3D;1">
                                 
    Chapter 210
    
    </option>
    <option  chapter-id="chapter-211" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-211">
                                 
    Chapter 211
    
    </option>
    <option  chapter-id="chapter-212" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-212">
                                 
    Chapter 212
    
    </option>
    <option  chapter-id="chapter-213" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-213">
                                 
    Chapter 213
    
    </option>
    <option  chapter-id="chapter-214" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-214">
                                 
    Chapter 214
    
    </option>
    <option  chapter-id="chapter-215" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-215">
                                 
    Chapter 215
    
    </option>
    <option  chapter-id="chapter-216" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-216?subsite&#x3D;1">
                                 
    Chapter 216
    
    </option>
    <option  chapter-id="chapter-217" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-217">
                                 
    Chapter 217
    
    </option>
    <option  chapter-id="chapter-218" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-218">
                                 
    Chapter 218
    
    </option>
    <option  chapter-id="chapter-219" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-219?subsite&#x3D;1">
                                 
    Chapter 219
    
    </option>
    <option  chapter-id="chapter-220" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-220?subsite&#x3D;1">
                                 
    Chapter 220
    
    </option>
    <option  chapter-id="chapter-221" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-221">
                                 
    Chapter 221
    
    </option>
    <option  chapter-id="chapter-222" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-222">
                                 
    Chapter 222
    
    </option>
    <option  chapter-id="chapter-223" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-223">
                                 
    Chapter 223
    
    </option>
    <option  chapter-id="chapter-224" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-224?subsite&#x3D;1">
                                 
    Chapter 224
    
    </option>
    <option  chapter-id="chapter-225" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-225">
                                 
    Chapter 225
    
    </option>
    <option  chapter-id="chapter-226" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-226">
                                 
    Chapter 226
    
    </option>
    <option  chapter-id="chapter-227" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-227">
                                 
    Chapter 227
    
    </option>
    <option  chapter-id="chapter-228" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-228">
                                 
    Chapter 228
    
    </option>
    <option  chapter-id="chapter-229" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-229">
                                 
    Chapter 229
    
    </option>
    <option  chapter-id="chapter-230" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-230?subsite&#x3D;1">
                                 
    Chapter 230
    
    </option>
    <option  chapter-id="chapter-231" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-231?subsite&#x3D;1">
                                 
    Chapter 231
    
    </option>
    <option  chapter-id="chapter-232" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-232?subsite&#x3D;1">
                                 
    Chapter 232
    
    </option>
    <option  chapter-id="chapter-233" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-233?subsite&#x3D;1">
                                 
    Chapter 233
    
    </option>
    <option  chapter-id="chapter-234" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-234?subsite&#x3D;1">
                                 
    Chapter 234
    
    </option>
    <option  chapter-id="chapter-235" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-235">
                                 
    Chapter 235
    
    </option>
    <option  chapter-id="chapter-236" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-236">
                                 
    Chapter 236
    
    </option>
    <option  chapter-id="chapter-237" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-237">
                                 
    Chapter 237
    
    </option>
    <option  chapter-id="chapter-238" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-238">
                                 
    Chapter 238
    
    </option>
    <option  chapter-id="chapter-239" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-239">
                                 
    Chapter 239
    
    </option>
    <option  chapter-id="chapter-240" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-240?subsite&#x3D;1">
                                 
    Chapter 240
    
    </option>
    <option  chapter-id="chapter-241" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-241?subsite&#x3D;1">
                                 
    Chapter 241
    
    </option>
    <option  chapter-id="chapter-242" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-242?subsite&#x3D;1">
                                 
    Chapter 242
    
    </option>
    <option  chapter-id="chapter-243" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-243">
                                 
    Chapter 243
    
    </option>
    <option  chapter-id="chapter-244" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-244?subsite&#x3D;1">
                                 
    Chapter 244
    
    </option>
    <option  chapter-id="chapter-245" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-245?subsite&#x3D;1">
                                 
    Chapter 245
    
    </option>
    <option  chapter-id="chapter-246" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-246?subsite&#x3D;1">
                                 
    Chapter 246
    
    </option>
    <option  chapter-id="chapter-247" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-247">
                                 
    Chapter 247
    
    </option>
    <option  chapter-id="chapter-248" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-248">
                                 
    Chapter 248
    
    </option>
    <option  chapter-id="chapter-249" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-249">
                                 
    Chapter 249
    
    </option>
    <option  chapter-id="chapter-250" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-250">
                                 
    Chapter 250
    
    </option>
    <option  chapter-id="chapter-251" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-251">
                                 
    Chapter 251
    
    </option>
    <option  chapter-id="chapter-252" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-252">
                                 
    Chapter 252
    
    </option>
    <option  chapter-id="chapter-253" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-253">
                                 
    Chapter 253
    
    </option>
    <option  chapter-id="chapter-254" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-254">
                                 
    Chapter 254
    
    </option>
    <option  chapter-id="chapter-255" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-255">
                                 
    Chapter 255
    
    </option>
    <option  chapter-id="chapter-256" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-256">
                                 
    Chapter 256
    
    </option>
    <option  chapter-id="chapter-257" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-257">
                                 
    Chapter 257
    
    </option>
    <option  chapter-id="chapter-258" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-258">
                                 
    Chapter 258
    
    </option>
    <option  chapter-id="chapter-259" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-259">
                                 
    Chapter 259
    
    </option>
    <option  chapter-id="chapter-260" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-260?subsite&#x3D;1">
                                 
    Chapter 260
    
    </option>
    <option  chapter-id="chapter-261" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-261">
                                 
    Chapter 261
    
    </option>
    <option  chapter-id="chapter-262" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-262">
                                 
    Chapter 262
    
    </option>
    <option  chapter-id="chapter-263" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-263">
                                 
    Chapter 263
    
    </option>
    <option  chapter-id="chapter-264" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-264">
                                 
    Chapter 264
    
    </option>
    <option  chapter-id="chapter-265" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-265">
                                 
    Chapter 265
    
    </option>
    <option  chapter-id="chapter-266" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-266">
                                 
    Chapter 266
    
    </option>
    <option  chapter-id="chapter-267" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-267">
                                 
    Chapter 267
    
    </option>
    <option  chapter-id="chapter-268" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-268">
                                 
    Chapter 268
    
    </option>
    <option  chapter-id="chapter-269" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-269">
                                 
    Chapter 269
    
    </option>
    <option  chapter-id="chapter-270" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-270?subsite&#x3D;1">
                                 
    Chapter 270
    
    </option>
    <option  chapter-id="chapter-271" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-271">
                                 
    Chapter 271
    
    </option>
    <option  chapter-id="chapter-272" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-272?subsite&#x3D;1">
                                 
    Chapter 272
    
    </option>
    <option  chapter-id="chapter-273" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-273">
                                 
    Chapter 273
    
    </option>
    <option  chapter-id="chapter-274" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-274">
                                 
    Chapter 274
    
    </option>
    <option  chapter-id="chapter-275" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-275">
                                 
    Chapter 275
    
    </option>
    <option  chapter-id="chapter-276" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-276">
                                 
    Chapter 276
    
    </option>
    <option  chapter-id="chapter-277" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-277">
                                 
    Chapter 277
    
    </option>
    <option  chapter-id="chapter-278" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-278">
                                 
    Chapter 278
    
    </option>
    <option  chapter-id="chapter-279" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-279?subsite&#x3D;1">
                                 
    Chapter 279
    
    </option>
    <option  chapter-id="chapter-280" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-280">
                                 
    Chapter 280
    
    </option>
    <option  chapter-id="chapter-281" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-281">
                                 
    Chapter 281
    
    </option>
    <option  chapter-id="chapter-282" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-282?subsite&#x3D;1">
                                 
    Chapter 282
    
    </option>
    <option  chapter-id="chapter-283" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-283">
                                 
    Chapter 283
    
    </option>
    <option  chapter-id="chapter-284" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-284">
                                 
    Chapter 284
    
    </option>
    <option  chapter-id="chapter-285" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-285?subsite&#x3D;1">
                                 
    Chapter 285
    
    </option>
    <option  chapter-id="chapter-286" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-286">
                                 
    Chapter 286
    
    </option>
    <option  chapter-id="chapter-287" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-287?subsite&#x3D;1">
                                 
    Chapter 287
    
    </option>
    <option  chapter-id="chapter-288" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-288">
                                 
    Chapter 288
    
    </option>
    <option  chapter-id="chapter-289" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-289?subsite&#x3D;1">
                                 
    Chapter 289
    
    </option>
    <option  chapter-id="chapter-290" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-290">
                                 
    Chapter 290
    
    </option>
    <option  chapter-id="chapter-291" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-291">
                                 
    Chapter 291
    
    </option>
    <option  chapter-id="chapter-292" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-292">
                                 
    Chapter 292
    
    </option>
    <option  chapter-id="chapter-293" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-293">
                                 
    Chapter 293
    
    </option>
    <option  chapter-id="chapter-294" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-294">
                                 
    Chapter 294
    
    </option>
    <option  chapter-id="chapter-295" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-295?subsite&#x3D;1">
                                 
    Chapter 295
    
    </option>
    <option  chapter-id="chapter-296" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-296">
                                 
    Chapter 296
    
    </option>
    <option  chapter-id="chapter-297" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-297?subsite&#x3D;1">
                                 
    Chapter 297
    
    </option>
    <option  chapter-id="chapter-298" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-298">
                                 
    Chapter 298
    
    </option>
    <option  chapter-id="chapter-299" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-299">
                                 
    Chapter 299
    
    </option>
    <option  chapter-id="chapter-300" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-300?subsite&#x3D;1">
                                 
    Chapter 300
    
    </option>
    <option  chapter-id="chapter-301" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-301">
                                 
    Chapter 301
    
    </option>
    <option  chapter-id="chapter-302" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-302?subsite&#x3D;1">
                                 
    Chapter 302
    
    </option>
    <option  chapter-id="chapter-303" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-303">
                                 
    Chapter 303
    
    </option>
    <option  chapter-id="chapter-304" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-304">
                                 
    Chapter 304
    
    </option>
    <option  chapter-id="chapter-305" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-305">
                                 
    Chapter 305
    
    </option>
    <option  chapter-id="chapter-306" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-306?subsite&#x3D;1">
                                 
    Chapter 306
    
    </option>
    <option  chapter-id="chapter-307" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-307?subsite&#x3D;1">
                                 
    Chapter 307
    
    </option>
    <option  chapter-id="chapter-308" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-308?subsite&#x3D;1">
                                 
    Chapter 308
    
    </option>
    <option  chapter-id="chapter-309" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-309">
                                 
    Chapter 309
    
    </option>
    <option  chapter-id="chapter-310" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-310">
                                 
    Chapter 310
    
    </option>
    <option  chapter-id="chapter-311" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-311?subsite&#x3D;1">
                                 
    Chapter 311
    
    </option>
    <option  chapter-id="chapter-312" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-312?subsite&#x3D;1">
                                 
    Chapter 312
    
    </option>
    <option  chapter-id="chapter-313" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-313?subsite&#x3D;1">
                                 
    Chapter 313
    
    </option>
    <option  chapter-id="chapter-314" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-314?subsite&#x3D;1">
                                 
    Chapter 314
    
    </option>
    <option  chapter-id="chapter-315" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-315?subsite&#x3D;1">
                                 
    Chapter 315
    
    </option>
    <option  chapter-id="chapter-316" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-316?subsite&#x3D;1">
                                 
    Chapter 316
    
    </option>
    <option  chapter-id="chapter-317" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-317?subsite&#x3D;1">
                                 
    Chapter 317
    
    </option>
    <option  chapter-id="chapter-318" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-318">
                                 
    Chapter 318
    
    </option>
    <option  chapter-id="chapter-319" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-319?subsite&#x3D;1">
                                 
    Chapter 319
    
    </option>
    <option  chapter-id="chapter-320" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-320?subsite&#x3D;1">
                                 
    Chapter 320
    
    </option>
    <option  chapter-id="chapter-321" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-321">
                                 
    Chapter 321
    
    </option>
    <option  chapter-id="chapter-322" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-322">
                                 
    Chapter 322
    
    </option>
    <option  chapter-id="chapter-323" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-323">
                                 
    Chapter 323
    
    </option>
    <option  chapter-id="chapter-324" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-324">
                                 
    Chapter 324
    
    </option>
    <option  chapter-id="chapter-325" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-325">
                                 
    Chapter 325
    
    </option>
    <option  chapter-id="chapter-326" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-326">
                                 
    Chapter 326
    
    </option>
    <option  chapter-id="chapter-327" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-327">
                                 
    Chapter 327
    
    </option>
    <option  chapter-id="chapter-328" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-328?subsite&#x3D;1">
                                 
    Chapter 328
    
    </option>
    <option  chapter-id="chapter-329" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-329">
                                 
    Chapter 329
    
    </option>
    <option  chapter-id="chapter-330" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-330">
                                 
    Chapter 330
    
    </option>
    <option  chapter-id="chapter-331" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-331">
                                 
    Chapter 331
    
    </option>
    <option  chapter-id="chapter-332" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-332?subsite&#x3D;1">
                                 
    Chapter 332
    
    </option>
    <option  chapter-id="chapter-333" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-333?subsite&#x3D;1">
                                 
    Chapter 333
    
    </option>
    <option  chapter-id="chapter-334" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-334?subsite&#x3D;1">
                                 
    Chapter 334
    
    </option>
    <option  chapter-id="chapter-335" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-335?subsite&#x3D;1">
                                 
    Chapter 335
    
    </option>
    <option  chapter-id="chapter-336" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-336?subsite&#x3D;1">
                                 
    Chapter 336
    
    </option>
    <option  chapter-id="chapter-337" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-337?subsite&#x3D;1">
                                 
    Chapter 337
    
    </option>
    <option  chapter-id="chapter-338" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-338?subsite&#x3D;1">
                                 
    Chapter 338
    
    </option>
    <option  chapter-id="chapter-339" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-339?subsite&#x3D;1">
                                 
    Chapter 339
    
    </option>
    <option  chapter-id="chapter-340" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-340">
                                 
    Chapter 340
    
    </option>
    <option  chapter-id="chapter-341" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-341">
                                 
    Chapter 341
    
    </option>
    <option  chapter-id="chapter-342" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-342?subsite&#x3D;1">
                                 
    Chapter 342
    
    </option>
    <option  chapter-id="chapter-343" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-343?subsite&#x3D;1">
                                 
    Chapter 343
    
    </option>
    <option  chapter-id="chapter-344" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-344?subsite&#x3D;1">
                                 
    Chapter 344
    
    </option>
    <option  chapter-id="chapter-345" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-345?subsite&#x3D;1">
                                 
    Chapter 345
    
    </option>
    <option  chapter-id="chapter-346" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-346">
                                 
    Chapter 346
    
    </option>
    <option  chapter-id="chapter-347" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-347?subsite&#x3D;1">
                                 
    Chapter 347
    
    </option>
    <option  chapter-id="chapter-348" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-348">
                                 
    Chapter 348
    
    </option>
    <option  chapter-id="chapter-349" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-349?subsite&#x3D;1">
                                 
    Chapter 349
    
    </option>
    <option  chapter-id="chapter-350" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-350?subsite&#x3D;1">
                                 
    Chapter 350
    
    </option>
    <option  chapter-id="chapter-351" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-351">
                                 
    Chapter 351
    
    </option>
    <option  chapter-id="chapter-352" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-352">
                                 
    Chapter 352
    
    </option>
    <option  chapter-id="chapter-353" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-353?subsite&#x3D;1">
                                 
    Chapter 353
    
    </option>
    <option  chapter-id="chapter-354" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-354?subsite&#x3D;1">
                                 
    Chapter 354
    
    </option>
    <option  chapter-id="chapter-355" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-355?subsite&#x3D;1">
                                 
    Chapter 355
    
    </option>
    <option  chapter-id="chapter-356" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-356">
                                 
    Chapter 356
    
    </option>
    <option  chapter-id="chapter-357" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-357?subsite&#x3D;1">
                                 
    Chapter 357
    
    </option>
    <option  chapter-id="chapter-358" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-358?subsite&#x3D;1">
                                 
    Chapter 358
    
    </option>
    <option  chapter-id="chapter-359" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-359">
                                 
    Chapter 359
    
    </option>
    <option  chapter-id="chapter-360" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-360">
                                 
    Chapter 360
    
    </option>
    <option  chapter-id="chapter-361" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-361?subsite&#x3D;1">
                                 
    Chapter 361
    
    </option>
    <option  chapter-id="chapter-362" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-362?subsite&#x3D;1">
                                 
    Chapter 362
    
    </option>
    <option  chapter-id="chapter-363" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-363?subsite&#x3D;1">
                                 
    Chapter 363
    
    </option>
    <option  chapter-id="chapter-364" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-364?subsite&#x3D;1">
                                 
    Chapter 364
    
    </option>
    <option  chapter-id="chapter-365" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-365?subsite&#x3D;1">
                                 
    Chapter 365
    
    </option>
    <option  chapter-id="chapter-366" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-366">
                                 
    Chapter 366
    
    </option>
    <option  chapter-id="chapter-367" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-367?subsite&#x3D;1">
                                 
    Chapter 367
    
    </option>
    <option  chapter-id="chapter-368" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-368">
                                 
    Chapter 368
    
    </option>
    <option  chapter-id="chapter-369" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-369">
                                 
    Chapter 369
    
    </option>
    <option  chapter-id="chapter-370" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-370">
                                 
    Chapter 370
    
    </option>
    <option  chapter-id="chapter-371" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-371">
                                 
    Chapter 371
    
    </option>
    <option  chapter-id="chapter-372" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-372">
                                 
    Chapter 372
    
    </option>
    <option  chapter-id="chapter-373" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-373?subsite&#x3D;1">
                                 
    Chapter 373
    
    </option>
    <option  chapter-id="chapter-374" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-374">
                                 
    Chapter 374
    
    </option>
    <option  chapter-id="chapter-375" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-375">
                                 
    Chapter 375
    
    </option>
    <option  chapter-id="chapter-376" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-376">
                                 
    Chapter 376
    
    </option>
    <option  chapter-id="chapter-377" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-377">
                                 
    Chapter 377
    
    </option>
    <option  chapter-id="chapter-378" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-378">
                                 
    Chapter 378
    
    </option>
    <option  chapter-id="chapter-379" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-379?subsite&#x3D;1">
                                 
    Chapter 379
    
    </option>
    <option  chapter-id="chapter-380" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-380">
                                 
    Chapter 380
    
    </option>
    <option  chapter-id="chapter-381" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-381?subsite&#x3D;1">
                                 
    Chapter 381
    
    </option>
    <option  chapter-id="chapter-382" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-382?subsite&#x3D;1">
                                 
    Chapter 382
    
    </option>
    <option  chapter-id="chapter-383" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-383">
                                 
    Chapter 383
    
    </option>
    <option  chapter-id="chapter-384" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-384?subsite&#x3D;1">
                                 
    Chapter 384
    
    </option>
    <option  chapter-id="chapter-385" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-385?subsite&#x3D;1">
                                 
    Chapter 385
    
    </option>
    <option  chapter-id="chapter-386" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-386?subsite&#x3D;1">
                                 
    Chapter 386
    
    </option>
    <option  chapter-id="chapter-387" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-387?subsite&#x3D;1">
                                 
    Chapter 387
    
    </option>
    <option  chapter-id="chapter-388" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-388?subsite&#x3D;1">
                                 
    Chapter 388
    
    </option>
    <option  chapter-id="chapter-389" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-389?subsite&#x3D;1">
                                 
    Chapter 389
    
    </option>
    <option  chapter-id="chapter-390" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-390">
                                 
    Chapter 390
    
    </option>
    <option  chapter-id="chapter-391" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-391?subsite&#x3D;1">
                                 
    Chapter 391
    
    </option>
    <option  chapter-id="chapter-392" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-392">
                                 
    Chapter 392
    
    </option>
    <option  chapter-id="chapter-393" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-393">
                                 
    Chapter 393
    
    </option>
    <option  chapter-id="chapter-394" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-394">
                                 
    Chapter 394
    
    </option>
    <option  chapter-id="chapter-395" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-395">
                                 
    Chapter 395
    
    </option>
    <option  chapter-id="chapter-396" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-396">
                                 
    Chapter 396
    
    </option>
    <option  chapter-id="chapter-397" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-397">
                                 
    Chapter 397
    
    </option>
    <option  chapter-id="chapter-398" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-398?subsite&#x3D;1">
                                 
    Chapter 398
    
    </option>
    <option  chapter-id="chapter-399" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-399?subsite&#x3D;1">
                                 
    Chapter 399
    
    </option>
    <option  chapter-id="chapter-400" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-400">
                                 
    Chapter 400
    
    </option>
    <option  chapter-id="chapter-401" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-401?subsite&#x3D;1">
                                 
    Chapter 401
    
    </option>
    <option  chapter-id="chapter-402" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-402">
                                 
    Chapter 402
    
    </option>
    <option  chapter-id="chapter-403" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-403">
                                 
    Chapter 403
    
    </option>
    <option  chapter-id="chapter-404" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-404?subsite&#x3D;1">
                                 
    Chapter 404
    
    </option>
    <option  chapter-id="chapter-405" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-405?subsite&#x3D;1">
                                 
    Chapter 405
    
    </option>
    <option  chapter-id="chapter-406" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-406?subsite&#x3D;1">
                                 
    Chapter 406
    
    </option>
    <option  chapter-id="chapter-407" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-407">
                                 
    Chapter 407
    
    </option>
    <option  chapter-id="chapter-408" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-408?subsite&#x3D;1">
                                 
    Chapter 408
    
    </option>
    <option  chapter-id="chapter-409" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-409?subsite&#x3D;1">
                                 
    Chapter 409
    
    </option>
    <option  chapter-id="chapter-410" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-410?subsite&#x3D;1">
                                 
    Chapter 410
    
    </option>
    <option  chapter-id="chapter-411" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-411?subsite&#x3D;1">
                                 
    Chapter 411
    
    </option>
    <option  chapter-id="chapter-412" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-412">
                                 
    Chapter 412
    
    </option>
    <option  chapter-id="chapter-413" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-413?subsite&#x3D;1">
                                 
    Chapter 413
    
    </option>
    <option  chapter-id="chapter-414" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-414?subsite&#x3D;1">
                                 
    Chapter 414
    
    </option>
    <option  chapter-id="chapter-415" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-415">
                                 
    Chapter 415
    
    </option>
    <option  chapter-id="chapter-416" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-416">
                                 
    Chapter 416
    
    </option>
    <option  chapter-id="chapter-417" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-417">
                                 
    Chapter 417
    
    </option>
    <option  chapter-id="chapter-418" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-418">
                                 
    Chapter 418
    
    </option>
    <option  chapter-id="chapter-419" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-419">
                                 
    Chapter 419
    
    </option>
    <option  chapter-id="chapter-420" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-420">
                                 
    Chapter 420
    
    </option>
    <option  chapter-id="chapter-421" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-421">
                                 
    Chapter 421
    
    </option>
    <option  chapter-id="chapter-422" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-422?subsite&#x3D;1">
                                 
    Chapter 422
    
    </option>
    <option  chapter-id="chapter-423" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-423?subsite&#x3D;1">
                                 
    Chapter 423
    
    </option>
    <option  chapter-id="chapter-424" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-424">
                                 
    Chapter 424
    
    </option>
    <option  chapter-id="chapter-425" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-425">
                                 
    Chapter 425
    
    </option>
    <option  chapter-id="chapter-426" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-426?subsite&#x3D;1">
                                 
    Chapter 426
    
    </option>
    <option  chapter-id="chapter-427" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-427?subsite&#x3D;1">
                                 
    Chapter 427
    
    </option>
    <option  chapter-id="chapter-428" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-428">
                                 
    Chapter 428
    
    </option>
    <option  chapter-id="chapter-429" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-429">
                                 
    Chapter 429
    
    </option>
    <option  chapter-id="chapter-430" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-430">
                                 
    Chapter 430
    
    </option>
    <option  chapter-id="chapter-431" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-431">
                                 
    Chapter 431
    
    </option>
    <option  chapter-id="chapter-432" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-432">
                                 
    Chapter 432
    
    </option>
    <option  chapter-id="chapter-433" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-433?subsite&#x3D;1">
                                 
    Chapter 433
    
    </option>
    <option  chapter-id="chapter-434" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-434?subsite&#x3D;1">
                                 
    Chapter 434
    
    </option>
    <option  chapter-id="chapter-435" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-435?subsite&#x3D;1">
                                 
    Chapter 435
    
    </option>
    <option  chapter-id="chapter-436" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-436?subsite&#x3D;1">
                                 
    Chapter 436
    
    </option>
    <option  chapter-id="chapter-437" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-437">
                                 
    Chapter 437
    
    </option>
    <option  chapter-id="chapter-438" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-438?subsite&#x3D;1">
                                 
    Chapter 438
    
    </option>
    <option  chapter-id="chapter-439" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-439?subsite&#x3D;1">
                                 
    Chapter 439
    
    </option>
    <option  chapter-id="chapter-440" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-440">
                                 
    Chapter 440
    
    </option>
    <option  chapter-id="chapter-441" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-441">
                                 
    Chapter 441
    
    </option>
    <option  chapter-id="chapter-442" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-442?subsite&#x3D;1">
                                 
    Chapter 442
    
    </option>
    <option  chapter-id="chapter-443" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-443">
                                 
    Chapter 443
    
    </option>
    <option  chapter-id="chapter-444" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-444">
                                 
    Chapter 444
    
    </option>
    <option  chapter-id="chapter-445" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-445">
                                 
    Chapter 445
    
    </option>
    <option  chapter-id="chapter-446" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-446?subsite&#x3D;1">
                                 
    Chapter 446
    
    </option>
    <option  chapter-id="chapter-447" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-447">
                                 
    Chapter 447
    
    </option>
    <option  chapter-id="chapter-448" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-448">
                                 
    Chapter 448
    
    </option>
    <option  chapter-id="chapter-449" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-449">
                                 
    Chapter 449
    
    </option>
    <option  chapter-id="chapter-450" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-450">
                                 
    Chapter 450
    
    </option>
    <option  chapter-id="chapter-451" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-451">
                                 
    Chapter 451
    
    </option>
    <option  chapter-id="chapter-452" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-452">
                                 
    Chapter 452
    
    </option>
    <option  chapter-id="chapter-453" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-453">
                                 
    Chapter 453
    
    </option>
    <option  chapter-id="chapter-454" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-454?subsite&#x3D;1">
                                 
    Chapter 454
    
    </option>
    <option  chapter-id="chapter-455" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-455?subsite&#x3D;1">
                                 
    Chapter 455
    
    </option>
    <option  chapter-id="chapter-456" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-456?subsite&#x3D;1">
                                 
    Chapter 456
    
    </option>
    <option  chapter-id="chapter-457" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-457?subsite&#x3D;1">
                                 
    Chapter 457
    
    </option>
    <option  chapter-id="chapter-458" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-458?subsite&#x3D;1">
                                 
    Chapter 458
    
    </option>
    <option  chapter-id="chapter-459" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-459?subsite&#x3D;1">
                                 
    Chapter 459
    
    </option>
    <option  chapter-id="chapter-460" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-460?subsite&#x3D;1">
                                 
    Chapter 460
    
    </option>
    <option  chapter-id="chapter-461" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-461">
                                 
    Chapter 461
    
    </option>
    <option  chapter-id="chapter-462" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-462">
                                 
    Chapter 462
    
    </option>
    <option  chapter-id="chapter-463" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-463?subsite&#x3D;1">
                                 
    Chapter 463
    
    </option>
    <option  chapter-id="chapter-464" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-464?subsite&#x3D;1">
                                 
    Chapter 464
    
    </option>
    <option  chapter-id="chapter-465" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-465">
                                 
    Chapter 465
    
    </option>
    <option  chapter-id="chapter-466" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-466">
                                 
    Chapter 466
    
    </option>
    <option  chapter-id="chapter-467" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-467">
                                 
    Chapter 467
    
    </option>
    <option  chapter-id="chapter-468" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-468?subsite&#x3D;1">
                                 
    Chapter 468
    
    </option>
    <option  chapter-id="chapter-469" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-469">
                                 
    Chapter 469
    
    </option>
    <option  chapter-id="chapter-470" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-470">
                                 
    Chapter 470
    
    </option>
    <option  chapter-id="chapter-471" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-471?subsite&#x3D;1">
                                 
    Chapter 471
    
    </option>
    <option  chapter-id="chapter-472" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-472?subsite&#x3D;1">
                                 
    Chapter 472
    
    </option>
    <option  chapter-id="chapter-473" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-473">
                                 
    Chapter 473
    
    </option>
    <option  chapter-id="chapter-474" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-474?subsite&#x3D;1">
                                 
    Chapter 474
    
    </option>
    <option  chapter-id="chapter-475" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-475?subsite&#x3D;1">
                                 
    Chapter 475
    
    </option>
    <option  chapter-id="chapter-476" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-476?subsite&#x3D;1">
                                 
    Chapter 476
    
    </option>
    <option  chapter-id="chapter-477" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-477?subsite&#x3D;1">
                                 
    Chapter 477
    
    </option>
    <option  chapter-id="chapter-478" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-478">
                                 
    Chapter 478
    
    </option>
    <option  chapter-id="chapter-479" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-479">
                                 
    Chapter 479
    
    </option>
    <option  chapter-id="chapter-480" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-480">
                                 
    Chapter 480
    
    </option>
    <option  chapter-id="chapter-481" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-481?subsite&#x3D;1">
                                 
    Chapter 481
    
    </option>
    <option  chapter-id="chapter-482" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-482">
                                 
    Chapter 482
    
    </option>
    <option  chapter-id="chapter-483" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-483">
                                 
    Chapter 483
    
    </option>
    <option  chapter-id="chapter-484" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-484">
                                 
    Chapter 484
    
    </option>
    <option  chapter-id="chapter-485" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-485?subsite&#x3D;1">
                                 
    Chapter 485
    
    </option>
    <option  chapter-id="chapter-486" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-486?subsite&#x3D;1">
                                 
    Chapter 486
    
    </option>
    <option  chapter-id="chapter-487" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-487">
                                 
    Chapter 487
    
    </option>
    <option  chapter-id="chapter-488" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-488">
                                 
    Chapter 488
    
    </option>
    <option  chapter-id="chapter-489" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-489">
                                 
    Chapter 489
    
    </option>
    <option  chapter-id="chapter-490" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-490?subsite&#x3D;1">
                                 
    Chapter 490
    
    </option>
    <option  chapter-id="chapter-491" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-491">
                                 
    Chapter 491
    
    </option>
    <option  chapter-id="chapter-492" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-492?subsite&#x3D;1">
                                 
    Chapter 492
    
    </option>
    <option  chapter-id="chapter-493" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-493">
                                 
    Chapter 493
    
    </option>
    <option  chapter-id="chapter-494" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-494">
                                 
    Chapter 494
    
    </option>
    <option  chapter-id="chapter-495" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-495">
                                 
    Chapter 495
    
    </option>
    <option  chapter-id="chapter-496" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-496?subsite&#x3D;1">
                                 
    Chapter 496
    
    </option>
    <option  chapter-id="chapter-497" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-497">
                                 
    Chapter 497
    
    </option>
    <option  chapter-id="chapter-498" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-498?subsite&#x3D;1">
                                 
    Chapter 498
    
    </option>
    <option  chapter-id="chapter-499" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-499">
                                 
    Chapter 499
    
    </option>
    <option  chapter-id="chapter-500" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-500">
                                 
    Chapter 500
    
    </option>
    <option  chapter-id="chapter-501" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-501">
                                 
    Chapter 501
    
    </option>
    <option  chapter-id="chapter-502" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-502?subsite&#x3D;1">
                                 
    Chapter 502
    
    </option>
    <option  chapter-id="chapter-503" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-503">
                                 
    Chapter 503
    
    </option>
    <option  chapter-id="chapter-504" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-504">
                                 
    Chapter 504
    
    </option>
    <option  chapter-id="chapter-505" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-505?subsite&#x3D;1">
                                 
    Chapter 505
    
    </option>
    <option  chapter-id="chapter-506" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-506">
                                 
    Chapter 506
    
    </option>
    <option  chapter-id="chapter-507" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-507?subsite&#x3D;1">
                                 
    Chapter 507
    
    </option>
    <option  chapter-id="chapter-508" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-508?subsite&#x3D;1">
                                 
    Chapter 508
    
    </option>
    <option  chapter-id="chapter-509" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-509">
                                 
    Chapter 509
    
    </option>
    <option  chapter-id="chapter-510" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-510">
                                 
    Chapter 510
    
    </option>
    <option  chapter-id="chapter-511" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-511?subsite&#x3D;1">
                                 
    Chapter 511
    
    </option>
    <option  chapter-id="chapter-512" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-512?subsite&#x3D;1">
                                 
    Chapter 512
    
    </option>
    <option  chapter-id="chapter-513" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-513?subsite&#x3D;1">
                                 
    Chapter 513
    
    </option>
    <option  chapter-id="chapter-514" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-514?subsite&#x3D;1">
                                 
    Chapter 514
    
    </option>
    <option  chapter-id="chapter-515" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-515?subsite&#x3D;1">
                                 
    Chapter 515
    
    </option>
    <option  chapter-id="chapter-516" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-516?subsite&#x3D;1">
                                 
    Chapter 516
    
    </option>
    <option  chapter-id="chapter-517" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-517">
                                 
    Chapter 517
    
    </option>
    <option  chapter-id="chapter-518" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-518">
                                 
    Chapter 518
    
    </option>
    <option  chapter-id="chapter-519" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-519">
                                 
    Chapter 519
    
    </option>
    <option  chapter-id="chapter-520" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-520?subsite&#x3D;1">
                                 
    Chapter 520
    
    </option>
    <option  chapter-id="chapter-521" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-521?subsite&#x3D;1">
                                 
    Chapter 521
    
    </option>
    <option  chapter-id="chapter-522" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-522">
                                 
    Chapter 522
    
    </option>
    <option  chapter-id="chapter-523" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-523">
                                 
    Chapter 523
    
    </option>
    <option  chapter-id="chapter-524" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-524?subsite&#x3D;1">
                                 
    Chapter 524
    
    </option>
    <option  chapter-id="chapter-525" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-525">
                                 
    Chapter 525
    
    </option>
    <option  chapter-id="chapter-526" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-526?subsite&#x3D;1">
                                 
    Chapter 526
    
    </option>
    <option  chapter-id="chapter-527" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-527?subsite&#x3D;1">
                                 
    Chapter 527
    
    </option>
    <option  chapter-id="chapter-528" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-528?subsite&#x3D;1">
                                 
    Chapter 528
    
    </option>
    <option  chapter-id="chapter-529" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-529?subsite&#x3D;1">
                                 
    Chapter 529
    
    </option>
    <option  chapter-id="chapter-530" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-530?subsite&#x3D;1">
                                 
    Chapter 530
    
    </option>
    <option  chapter-id="chapter-531" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-531?subsite&#x3D;1">
                                 
    Chapter 531
    
    </option>
    <option  chapter-id="chapter-532" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-532">
                                 
    Chapter 532
    
    </option>
    <option  chapter-id="chapter-533" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-533?subsite&#x3D;1">
                                 
    Chapter 533
    
    </option>
    <option  chapter-id="chapter-534" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-534">
                                 
    Chapter 534
    
    </option>
    <option  chapter-id="chapter-535" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-535">
                                 
    Chapter 535
    
    </option>
    <option  chapter-id="chapter-536" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-536">
                                 
    Chapter 536
    
    </option>
    <option  chapter-id="chapter-537" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-537?subsite&#x3D;1">
                                 
    Chapter 537
    
    </option>
    <option  chapter-id="chapter-538" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-538">
                                 
    Chapter 538
    
    </option>
    <option  chapter-id="chapter-539" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-539?subsite&#x3D;1">
                                 
    Chapter 539
    
    </option>
    <option  chapter-id="chapter-540" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-540?subsite&#x3D;1">
                                 
    Chapter 540
    
    </option>
    <option  chapter-id="chapter-541" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-541">
                                 
    Chapter 541
    
    </option>
    <option  chapter-id="chapter-542" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-542">
                                 
    Chapter 542
    
    </option>
    <option  chapter-id="chapter-543" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-543?subsite&#x3D;1">
                                 
    Chapter 543
    
    </option>
    <option  chapter-id="chapter-544" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-544">
                                 
    Chapter 544
    
    </option>
    <option  chapter-id="chapter-545" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-545?subsite&#x3D;1">
                                 
    Chapter 545
    
    </option>
    <option  chapter-id="chapter-546" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-546?subsite&#x3D;1">
                                 
    Chapter 546
    
    </option>
    <option  chapter-id="chapter-547" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-547">
                                 
    Chapter 547
    
    </option>
    <option  chapter-id="chapter-548" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-548">
                                 
    Chapter 548
    
    </option>
    <option  chapter-id="chapter-549" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-549">
                                 
    Chapter 549
    
    </option>
    <option  chapter-id="chapter-550" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-550?subsite&#x3D;1">
                                 
    Chapter 550
    
    </option>
    <option  chapter-id="chapter-551" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-551">
                                 
    Chapter 551
    
    </option>
    <option  chapter-id="chapter-552" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-552?subsite&#x3D;1">
                                 
    Chapter 552
    
    </option>
    <option  chapter-id="chapter-553" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-553">
                                 
    Chapter 553
    
    </option>
    <option  chapter-id="chapter-554" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-554">
                                 
    Chapter 554
    
    </option>
    <option  chapter-id="chapter-555" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-555?subsite&#x3D;1">
                                 
    Chapter 555
    
    </option>
    <option  chapter-id="chapter-556" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-556">
                                 
    Chapter 556
    
    </option>
    <option  chapter-id="chapter-557" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-557?subsite&#x3D;1">
                                 
    Chapter 557
    
    </option>
    <option  chapter-id="chapter-558" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-558?subsite&#x3D;1">
                                 
    Chapter 558
    
    </option>
    <option  chapter-id="chapter-559" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-559?subsite&#x3D;1">
                                 
    Chapter 559
    
    </option>
    <option  chapter-id="chapter-560" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-560">
                                 
    Chapter 560
    
    </option>
    <option  chapter-id="chapter-561" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-561">
                                 
    Chapter 561
    
    </option>
    <option  chapter-id="chapter-562" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-562?subsite&#x3D;1">
                                 
    Chapter 562
    
    </option>
    <option  chapter-id="chapter-563" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-563?subsite&#x3D;1">
                                 
    Chapter 563
    
    </option>
    <option  chapter-id="chapter-564" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-564">
                                 
    Chapter 564
    
    </option>
    <option  chapter-id="chapter-565" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-565">
                                 
    Chapter 565
    
    </option>
    <option  chapter-id="chapter-566" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-566?subsite&#x3D;1">
                                 
    Chapter 566
    
    </option>
    <option  chapter-id="chapter-567" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-567?subsite&#x3D;1">
                                 
    Chapter 567
    
    </option>
    <option  chapter-id="chapter-568" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-568">
                                 
    Chapter 568
    
    </option>
    <option  chapter-id="chapter-569" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-569?subsite&#x3D;1">
                                 
    Chapter 569
    
    </option>
    <option  chapter-id="chapter-570" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-570?subsite&#x3D;1">
                                 
    Chapter 570
    
    </option>
    <option  chapter-id="chapter-571" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-571">
                                 
    Chapter 571
    
    </option>
    <option  chapter-id="chapter-572" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-572?subsite&#x3D;1">
                                 
    Chapter 572
    
    </option>
    <option  chapter-id="chapter-573" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-573">
                                 
    Chapter 573
    
    </option>
    <option  chapter-id="chapter-574" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-574">
                                 
    Chapter 574
    
    </option>
    <option  chapter-id="chapter-575" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-575?subsite&#x3D;1">
                                 
    Chapter 575
    
    </option>
    <option  chapter-id="chapter-576" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-576">
                                 
    Chapter 576
    
    </option>
    <option  chapter-id="chapter-577" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-577">
                                 
    Chapter 577
    
    </option>
    <option  chapter-id="chapter-578" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-578">
                                 
    Chapter 578
    
    </option>
    <option  chapter-id="chapter-579" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-579?subsite&#x3D;1">
                                 
    Chapter 579
    
    </option>
    <option  chapter-id="chapter-580" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-580">
                                 
    Chapter 580
    
    </option>
    <option  chapter-id="chapter-581" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-581">
                                 
    Chapter 581
    
    </option>
    <option  chapter-id="chapter-582" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-582">
                                 
    Chapter 582
    
    </option>
    <option  chapter-id="chapter-583" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-583?subsite&#x3D;1">
                                 
    Chapter 583
    
    </option>
    <option  chapter-id="chapter-584" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-584?subsite&#x3D;1">
                                 
    Chapter 584
    
    </option>
    <option  chapter-id="chapter-585" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-585">
                                 
    Chapter 585
    
    </option>
    <option  chapter-id="chapter-586" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-586?subsite&#x3D;1">
                                 
    Chapter 586
    
    </option>
    <option  chapter-id="chapter-587" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-587?subsite&#x3D;1">
                                 
    Chapter 587
    
    </option>
    <option  chapter-id="chapter-588" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-588">
                                 
    Chapter 588
    
    </option>
    <option  chapter-id="chapter-589" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-589">
                                 
    Chapter 589
    
    </option>
    <option  chapter-id="chapter-590" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-590?subsite&#x3D;1">
                                 
    Chapter 590
    
    </option>
    <option  chapter-id="chapter-591" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-591?subsite&#x3D;1">
                                 
    Chapter 591
    
    </option>
    <option  chapter-id="chapter-592" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-592?subsite&#x3D;1">
                                 
    Chapter 592
    
    </option>
    <option  chapter-id="chapter-593" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-593?subsite&#x3D;1">
                                 
    Chapter 593
    
    </option>
    <option  chapter-id="chapter-594" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-594">
                                 
    Chapter 594
    
    </option>
    <option  chapter-id="chapter-595" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-595?subsite&#x3D;1">
                                 
    Chapter 595
    
    </option>
    <option  chapter-id="chapter-596" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-596">
                                 
    Chapter 596
    
    </option>
    <option  chapter-id="chapter-597" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-597">
                                 
    Chapter 597
    
    </option>
    <option  chapter-id="chapter-598" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-598?subsite&#x3D;1">
                                 
    Chapter 598
    
    </option>
    <option  chapter-id="chapter-599" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-599">
                                 
    Chapter 599
    
    </option>
    <option  chapter-id="chapter-600" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-600?subsite&#x3D;1">
                                 
    Chapter 600
    
    </option>
    <option  chapter-id="chapter-601" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-601">
                                 
    Chapter 601
    
    </option>
    <option  chapter-id="chapter-602" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-602">
                                 
    Chapter 602
    
    </option>
    <option  chapter-id="chapter-603" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-603">
                                 
    Chapter 603
    
    </option>
    <option  chapter-id="chapter-604" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-604">
                                 
    Chapter 604
    
    </option>
    <option  chapter-id="chapter-605" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-605">
                                 
    Chapter 605
    
    </option>
    <option  chapter-id="chapter-606" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-606?subsite&#x3D;1">
                                 
    Chapter 606
    
    </option>
    <option  chapter-id="chapter-607" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-607">
                                 
    Chapter 607
    
    </option>
    <option  chapter-id="chapter-608" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-608">
                                 
    Chapter 608
    
    </option>
    <option  chapter-id="chapter-609" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-609?subsite&#x3D;1">
                                 
    Chapter 609
    
    </option>
    <option  chapter-id="chapter-610" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-610?subsite&#x3D;1">
                                 
    Chapter 610
    
    </option>
    <option  chapter-id="chapter-611" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-611?subsite&#x3D;1">
                                 
    Chapter 611
    
    </option>
    <option  chapter-id="chapter-612" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-612?subsite&#x3D;1">
                                 
    Chapter 612
    
    </option>
    <option  chapter-id="chapter-613" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-613">
                                 
    Chapter 613
    
    </option>
    <option  chapter-id="chapter-614" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-614">
                                 
    Chapter 614
    
    </option>
    <option  chapter-id="chapter-615" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-615?subsite&#x3D;1">
                                 
    Chapter 615
    
    </option>
    <option  chapter-id="chapter-616" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-616?subsite&#x3D;1">
                                 
    Chapter 616
    
    </option>
    <option  chapter-id="chapter-617" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-617?subsite&#x3D;1">
                                 
    Chapter 617
    
    </option>
    <option  chapter-id="chapter-618" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-618?subsite&#x3D;1">
                                 
    Chapter 618
    
    </option>
    <option  chapter-id="chapter-619" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-619?subsite&#x3D;1">
                                 
    Chapter 619
    
    </option>
    <option  chapter-id="chapter-620" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-620">
                                 
    Chapter 620
    
    </option>
    <option  chapter-id="chapter-621" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-621?subsite&#x3D;1">
                                 
    Chapter 621
    
    </option>
    <option  chapter-id="chapter-622" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-622">
                                 
    Chapter 622
    
    </option>
    <option  chapter-id="chapter-623" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-623?subsite&#x3D;1">
                                 
    Chapter 623
    
    </option>
    <option  chapter-id="chapter-624" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-624">
                                 
    Chapter 624
    
    </option>
    <option  chapter-id="chapter-625" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-625?subsite&#x3D;1">
                                 
    Chapter 625
    
    </option>
    <option  chapter-id="chapter-626" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-626">
                                 
    Chapter 626
    
    </option>
    <option  chapter-id="chapter-627" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-627">
                                 
    Chapter 627
    
    </option>
    <option  chapter-id="chapter-628" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-628?subsite&#x3D;1">
                                 
    Chapter 628
    
    </option>
    <option  chapter-id="chapter-629" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-629">
                                 
    Chapter 629
    
    </option>
    <option  chapter-id="chapter-630" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-630?subsite&#x3D;1">
                                 
    Chapter 630
    
    </option>
    <option  chapter-id="chapter-631" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-631?subsite&#x3D;1">
                                 
    Chapter 631
    
    </option>
    <option  chapter-id="chapter-632" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-632?subsite&#x3D;1">
                                 
    Chapter 632
    
    </option>
    <option  chapter-id="chapter-633" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-633?subsite&#x3D;1">
                                 
    Chapter 633
    
    </option>
    <option  chapter-id="chapter-634-ascension" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-634-ascension">
                                 
    Chapter 634 Ascension
    
    </option>
    <option  chapter-id="chapter-635-this-is-chanaea" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-635-this-is-chanaea">
                                 
    Chapter 635 This Is Chanaea
    
    </option>
    <option  chapter-id="chapter-636-fifty-miles" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-636-fifty-miles?subsite&#x3D;1">
                                 
    Chapter 636 Fifty Miles
    
    </option>
    <option  chapter-id="chapter-637" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-637?subsite&#x3D;1">
                                 
    Chapter 637
    
    </option>
    <option  chapter-id="chapter-638" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-638">
                                 
    Chapter 638
    
    </option>
    <option  chapter-id="chapter-639" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-639">
                                 
    Chapter 639
    
    </option>
    <option  chapter-id="chapter-640" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-640?subsite&#x3D;1">
                                 
    Chapter 640
    
    </option>
    <option  chapter-id="chapter-641" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-641?subsite&#x3D;1">
                                 
    Chapter 641
    
    </option>
    <option  chapter-id="chapter-642" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-642?subsite&#x3D;1">
                                 
    Chapter 642
    
    </option>
    <option  chapter-id="chapter-643" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-643">
                                 
    Chapter 643
    
    </option>
    <option  chapter-id="chapter-644" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-644?subsite&#x3D;1">
                                 
    Chapter 644
    
    </option>
    <option  chapter-id="chapter-645" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-645?subsite&#x3D;1">
                                 
    Chapter 645
    
    </option>
    <option  chapter-id="chapter-646" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-646?subsite&#x3D;1">
                                 
    Chapter 646
    
    </option>
    <option  chapter-id="chapter-647" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-647?subsite&#x3D;1">
                                 
    Chapter 647
    
    </option>
    <option  chapter-id="chapter-648" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-648?subsite&#x3D;1">
                                 
    Chapter 648
    
    </option>
    <option  chapter-id="chapter-649" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-649?subsite&#x3D;1">
                                 
    Chapter 649
    
    </option>
    <option  chapter-id="chapter-650" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-650?subsite&#x3D;1">
                                 
    Chapter 650
    
    </option>
    <option  chapter-id="chapter-651" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-651">
                                 
    Chapter 651
    
    </option>
    <option  chapter-id="chapter-652" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-652">
                                 
    Chapter 652
    
    </option>
    <option  chapter-id="chapter-653" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-653?subsite&#x3D;1">
                                 
    Chapter 653
    
    </option>
    <option  chapter-id="chapter-654" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-654?subsite&#x3D;1">
                                 
    Chapter 654
    
    </option>
    <option  chapter-id="chapter-655" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-655">
                                 
    Chapter 655
    
    </option>
    <option  chapter-id="chapter-656" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-656?subsite&#x3D;1">
                                 
    Chapter 656
    
    </option>
    <option  chapter-id="chapter-657" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-657?subsite&#x3D;1">
                                 
    Chapter 657
    
    </option>
    <option  chapter-id="chapter-658" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-658">
                                 
    Chapter 658
    
    </option>
    <option  chapter-id="chapter-659" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-659">
                                 
    Chapter 659
    
    </option>
    <option  chapter-id="chapter-660" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-660">
                                 
    Chapter 660
    
    </option>
    <option  chapter-id="chapter-661" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-661?subsite&#x3D;1">
                                 
    Chapter 661
    
    </option>
    <option  chapter-id="chapter-662" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-662">
                                 
    Chapter 662
    
    </option>
    <option  chapter-id="chapter-663" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-663?subsite&#x3D;1">
                                 
    Chapter 663
    
    </option>
    <option  chapter-id="chapter-664" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-664?subsite&#x3D;1">
                                 
    Chapter 664
    
    </option>
    <option  chapter-id="chapter-665" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-665">
                                 
    Chapter 665
    
    </option>
    <option  chapter-id="chapter-666" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-666">
                                 
    Chapter 666
    
    </option>
    <option  chapter-id="chapter-667" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-667?subsite&#x3D;1">
                                 
    Chapter 667
    
    </option>
    <option  chapter-id="chapter-668" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-668?subsite&#x3D;1">
                                 
    Chapter 668
    
    </option>
    <option  chapter-id="chapter-669" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-669">
                                 
    Chapter 669
    
    </option>
    <option  chapter-id="chapter-670" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-670?subsite&#x3D;1">
                                 
    Chapter 670
    
    </option>
    <option  chapter-id="chapter-671" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-671">
                                 
    Chapter 671
    
    </option>
    <option  chapter-id="chapter-672" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-672?subsite&#x3D;1">
                                 
    Chapter 672
    
    </option>
    <option  chapter-id="chapter-673" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-673?subsite&#x3D;1">
                                 
    Chapter 673
    
    </option>
    <option  chapter-id="chapter-674" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-674?subsite&#x3D;1">
                                 
    Chapter 674
    
    </option>
    <option  chapter-id="chapter-675" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-675?subsite&#x3D;1">
                                 
    Chapter 675
    
    </option>
    <option  chapter-id="chapter-676" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-676?subsite&#x3D;1">
                                 
    Chapter 676
    
    </option>
    <option  chapter-id="chapter-677" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-677?subsite&#x3D;1">
                                 
    Chapter 677
    
    </option>
    <option  chapter-id="chapter-678" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-678">
                                 
    Chapter 678
    
    </option>
    <option  chapter-id="chapter-679" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-679?subsite&#x3D;1">
                                 
    Chapter 679
    
    </option>
    <option  chapter-id="chapter-680" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-680?subsite&#x3D;1">
                                 
    Chapter 680
    
    </option>
    <option  chapter-id="chapter-681" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-681?subsite&#x3D;1">
                                 
    Chapter 681
    
    </option>
    <option  chapter-id="chapter-682" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-682?subsite&#x3D;1">
                                 
    Chapter 682
    
    </option>
    <option  chapter-id="chapter-683" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-683">
                                 
    Chapter 683
    
    </option>
    <option  chapter-id="chapter-684" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-684">
                                 
    Chapter 684
    
    </option>
    <option  chapter-id="chapter-685" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-685">
                                 
    Chapter 685
    
    </option>
    <option  chapter-id="chapter-686" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-686">
                                 
    Chapter 686
    
    </option>
    <option  chapter-id="chapter-687" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-687?subsite&#x3D;1">
                                 
    Chapter 687
    
    </option>
    <option  chapter-id="chapter-688" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-688?subsite&#x3D;1">
                                 
    Chapter 688
    
    </option>
    <option  chapter-id="chapter-689" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-689?subsite&#x3D;1">
                                 
    Chapter 689
    
    </option>
    <option  chapter-id="chapter-690" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-690?subsite&#x3D;1">
                                 
    Chapter 690
    
    </option>
    <option  chapter-id="chapter-691" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-691?subsite&#x3D;1">
                                 
    Chapter 691
    
    </option>
    <option  chapter-id="chapter-692" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-692">
                                 
    Chapter 692
    
    </option>
    <option  chapter-id="chapter-693" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-693?subsite&#x3D;1">
                                 
    Chapter 693
    
    </option>
    <option  chapter-id="chapter-694" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-694">
                                 
    Chapter 694
    
    </option>
    <option  chapter-id="chapter-695" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-695">
                                 
    Chapter 695
    
    </option>
    <option  chapter-id="chapter-696" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-696">
                                 
    Chapter 696
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-697" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-697">
                                 
    The Legendary Man Chapter 697
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-698" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-698">
                                 
    The Legendary Man Chapter 698
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-699" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-699?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 699
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-700" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-700?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 700
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-701" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-701?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 701
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-702" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-702">
                                 
    The Legendary Man Chapter 702
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-703" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-703">
                                 
    The Legendary Man Chapter 703
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-704" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-704?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 704
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-705" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-705?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 705
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-706" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-706">
                                 
    The Legendary Man Chapter 706
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-707" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-707?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 707
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-708" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-708?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 708
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-709" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-709?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 709
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-710" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-710?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 710
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-711" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-711?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 711
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-712" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-712">
                                 
    The Legendary Man Chapter 712
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-713" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-713">
                                 
    The Legendary Man Chapter 713
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-714" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-714?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 714
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-715" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-715?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 715
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-716" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-716">
                                 
    The Legendary Man Chapter 716
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-717" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-717">
                                 
    The Legendary Man Chapter 717
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-718" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-718?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 718
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-719" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-719">
                                 
    The Legendary Man Chapter 719
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-720" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-720?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 720
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-721" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-721?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 721
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-722" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-722?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 722
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-723" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-723">
                                 
    The Legendary Man Chapter 723
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-724" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-724">
                                 
    The Legendary Man Chapter 724
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-725" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-725">
                                 
    The Legendary Man Chapter 725
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-726" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-726?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 726
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-727" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-727">
                                 
    The Legendary Man Chapter 727
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-728" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-728?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 728
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-729" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-729?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 729
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-730" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-730?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 730
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-731" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-731">
                                 
    The Legendary Man Chapter 731
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-732" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-732?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 732
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-733" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-733?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 733
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-734" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-734">
                                 
    The Legendary Man Chapter 734
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-735" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-735?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 735
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-736" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-736?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 736
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-737" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-737?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 737
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-738" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-738?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 738
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-739" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-739">
                                 
    The Legendary Man Chapter 739
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-740" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-740?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 740
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-741" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-741">
                                 
    The Legendary Man Chapter 741
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-742" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-742?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 742
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-743" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-743">
                                 
    The Legendary Man Chapter 743
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-744" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-744">
                                 
    The Legendary Man Chapter 744
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-745" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-745">
                                 
    The Legendary Man Chapter 745
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-746" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-746">
                                 
    The Legendary Man Chapter 746
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-747" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-747">
                                 
    The Legendary Man Chapter 747
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-748" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-748">
                                 
    The Legendary Man Chapter 748
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-749" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-749?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 749
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-750" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-750?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 750
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-751" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-751?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 751
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-752" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-752?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 752
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-753" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-753?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 753
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-754" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-754">
                                 
    The Legendary Man Chapter 754
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-755" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-755?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 755
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-756" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-756?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 756
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-757" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-757">
                                 
    The Legendary Man Chapter 757
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-758" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-758?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 758
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-759" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-759">
                                 
    The Legendary Man Chapter 759
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-760" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-760">
                                 
    The Legendary Man Chapter 760
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-761" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-761">
                                 
    The Legendary Man Chapter 761
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-762" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-762">
                                 
    The Legendary Man Chapter 762
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-763" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-763">
                                 
    The Legendary Man Chapter 763
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-764" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-764?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 764
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-765" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-765?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 765
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-766" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-766?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 766
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-767" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-767?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 767
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-768" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-768">
                                 
    The Legendary Man Chapter 768
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-769" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-769?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 769
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-770" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-770?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 770
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-771" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-771?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 771
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-772" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-772?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 772
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-773" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-773?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 773
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-774" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-774">
                                 
    The Legendary Man Chapter 774
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-775" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-775?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 775
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-776" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-776?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 776
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-777" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-777?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 777
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-778" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-778?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 778
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-779" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-779?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 779
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-780" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-780?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 780
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-781" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-781">
                                 
    The Legendary Man Chapter 781
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-782" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-782?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 782
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-783" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-783">
                                 
    The Legendary Man Chapter 783
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-784" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-784">
                                 
    The Legendary Man Chapter 784
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-785" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-785">
                                 
    The Legendary Man Chapter 785
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-786" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-786?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 786
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-787" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-787">
                                 
    The Legendary Man Chapter 787
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-788" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-788?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 788
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-789" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-789?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 789
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-790" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-790?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 790
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-791" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-791">
                                 
    The Legendary Man Chapter 791
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-792" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-792?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 792
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-793" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-793">
                                 
    The Legendary Man Chapter 793
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-794" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-794">
                                 
    The Legendary Man Chapter 794
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-795" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-795?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 795
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-796" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-796">
                                 
    The Legendary Man Chapter 796
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-797" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-797?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 797
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-798" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-798?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 798
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-799" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-799">
                                 
    The Legendary Man Chapter 799
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-800" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-800?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 800
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-801" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-801?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 801
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-802" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-802?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 802
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-803" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-803">
                                 
    The Legendary Man Chapter 803
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-804" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-804?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 804
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-805" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-805?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 805
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-806" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-806">
                                 
    The Legendary Man Chapter 806
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-807" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-807">
                                 
    The Legendary Man Chapter 807
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-808" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-808?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 808
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-809" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-809?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 809
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-810" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-810?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 810
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-811" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-811?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 811
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-812" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-812?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 812
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-813" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-813">
                                 
    The Legendary Man Chapter 813
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-814" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-814">
                                 
    The Legendary Man Chapter 814
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-815" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-815">
                                 
    The Legendary Man Chapter 815
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-816" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-816?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 816
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-817" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-817?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 817
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-818" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-818?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 818
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-819" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-819">
                                 
    The Legendary Man Chapter 819
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-820" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-820">
                                 
    The Legendary Man Chapter 820
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-821" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-821">
                                 
    The Legendary Man Chapter 821
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-822" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-822">
                                 
    The Legendary Man Chapter 822
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-823" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-823">
                                 
    The Legendary Man Chapter 823
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-824" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-824">
                                 
    The Legendary Man Chapter 824
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-825" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-825">
                                 
    The Legendary Man Chapter 825
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-826" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-826">
                                 
    The Legendary Man Chapter 826
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-827" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-827">
                                 
    The Legendary Man Chapter 827
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-828" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-828">
                                 
    The Legendary Man Chapter 828
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-829" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-829?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 829
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-830" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-830">
                                 
    The Legendary Man Chapter 830
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-831" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-831?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 831
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-832" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-832?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 832
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-833" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-833?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 833
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-834" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-834?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 834
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-835" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-835?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 835
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-836" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-836">
                                 
    The Legendary Man Chapter 836
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-837" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-837?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 837
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-838" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-838?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 838
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-839" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-839">
                                 
    The Legendary Man Chapter 839
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-840" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-840?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 840
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-841" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-841?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 841
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-842" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-842">
                                 
    The Legendary Man Chapter 842
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-843" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-843">
                                 
    The Legendary Man Chapter 843
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-844" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-844?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 844
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-845" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-845">
                                 
    The Legendary Man Chapter 845
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-846" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-846?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 846
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-847" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-847?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 847
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-848" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-848?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 848
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-849" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-849">
                                 
    The Legendary Man Chapter 849
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-850" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-850?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 850
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-851" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-851?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 851
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-852" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-852?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 852
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-853" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-853">
                                 
    The Legendary Man Chapter 853
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-854" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-854?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 854
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-855" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-855">
                                 
    The Legendary Man Chapter 855
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-856" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-856?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 856
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-857" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-857?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 857
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-858" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-858">
                                 
    The Legendary Man Chapter 858
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-859" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-859?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 859
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-860" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-860">
                                 
    The Legendary Man Chapter 860
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-861" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-861?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 861
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-862" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-862?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 862
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-863" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-863?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 863
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-864" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-864">
                                 
    The Legendary Man Chapter 864
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-865" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-865?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 865
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-866" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-866?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 866
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-867" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-867?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 867
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-868" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-868?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 868
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-869" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-869?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 869
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-870" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-870?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 870
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-871" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-871?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 871
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-872" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-872">
                                 
    The Legendary Man Chapter 872
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-873" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-873">
                                 
    The Legendary Man Chapter 873
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-874" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-874">
                                 
    The Legendary Man Chapter 874
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-875" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-875?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 875
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-876" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-876">
                                 
    The Legendary Man Chapter 876
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-877" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-877">
                                 
    The Legendary Man Chapter 877
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-878" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-878">
                                 
    The Legendary Man Chapter 878
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-879" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-879?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 879
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-880" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-880">
                                 
    The Legendary Man Chapter 880
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-881" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-881">
                                 
    The Legendary Man Chapter 881
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-882" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-882?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 882
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-883" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-883?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 883
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-884" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-884?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 884
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-885" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-885?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 885
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-886" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-886?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 886
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-887" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-887">
                                 
    The Legendary Man Chapter 887
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-888" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-888?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 888
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-889" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-889?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 889
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-890" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-890">
                                 
    The Legendary Man Chapter 890
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-891" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-891?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 891
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-892" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-892">
                                 
    The Legendary Man Chapter 892
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-893" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-893?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 893
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-894" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-894?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 894
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-895" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-895">
                                 
    The Legendary Man Chapter 895
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-896" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-896?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 896
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-897" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-897?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 897
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-898" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-898?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 898
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-899" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-899?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 899
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-900" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-900?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 900
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-901" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-901?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 901
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-902" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-902?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 902
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-903" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-903?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 903
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-904" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-904?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 904
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-905" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-905?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 905
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-906" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-906?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 906
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-907" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-907?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 907
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-908" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-908">
                                 
    The Legendary Man Chapter 908
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-909" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-909?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 909
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-910" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-910">
                                 
    The Legendary Man Chapter 910
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-911" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-911?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 911
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-912" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-912?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 912
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-913" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-913?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 913
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-914" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-914?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 914
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-915" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-915">
                                 
    The Legendary Man Chapter 915
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-916" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-916?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 916
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-917" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-917?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 917
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-918" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-918?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 918
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-919" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-919">
                                 
    The Legendary Man Chapter 919
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-920" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-920?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 920
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-921" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-921?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 921
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-922" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-922?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 922
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-923" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-923">
                                 
    The Legendary Man Chapter 923
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-924" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-924?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 924
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-925" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-925">
                                 
    The Legendary Man Chapter 925
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-926" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-926?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 926
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-927" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-927?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 927
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-928" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-928?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 928
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-929" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-929?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 929
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-930" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-930?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 930
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-931" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-931?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 931
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-932" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-932?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 932
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-933" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-933?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 933
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-934" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-934?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 934
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-935" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-935?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 935
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-936" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-936?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 936
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-937" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-937">
                                 
    The Legendary Man Chapter 937
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-938" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-938?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 938
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-939" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-939?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 939
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-940" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-940?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 940
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-941" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-941?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 941
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-942" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-942?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 942
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-943" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-943?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 943
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-944" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-944?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 944
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-945" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-945?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 945
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-946" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-946?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 946
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-947" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-947?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 947
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-948" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-948?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 948
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-949" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-949?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 949
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-950" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-950">
                                 
    The Legendary Man Chapter 950
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-951" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-951?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 951
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-952" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-952">
                                 
    The Legendary Man Chapter 952
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-953" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-953">
                                 
    The Legendary Man Chapter 953
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-954" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-954?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 954
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-955" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-955?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 955
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-956" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-956?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 956
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-957" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-957?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 957
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-958" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-958">
                                 
    The Legendary Man Chapter 958
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-959" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-959">
                                 
    The Legendary Man Chapter 959
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-960" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-960?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 960
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-961" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-961?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 961
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-962" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-962?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 962
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-963" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-963?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 963
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-964" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-964?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 964
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-965" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-965">
                                 
    The Legendary Man Chapter 965
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-966" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-966?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 966
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-967" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-967">
                                 
    The Legendary Man Chapter 967
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-968" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-968">
                                 
    The Legendary Man Chapter 968
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-969" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-969">
                                 
    The Legendary Man Chapter 969
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-970" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-970">
                                 
    The Legendary Man Chapter 970
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-971" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-971?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 971
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-972" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-972">
                                 
    The Legendary Man Chapter 972
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-973" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-973?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 973
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-974" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-974">
                                 
    The Legendary Man Chapter 974
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-975" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-975">
                                 
    The Legendary Man Chapter 975
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-976" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-976?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 976
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-977" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-977?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 977
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-978" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-978">
                                 
    The Legendary Man Chapter 978
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-979" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-979">
                                 
    The Legendary Man Chapter 979
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-980" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-980">
                                 
    The Legendary Man Chapter 980
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-981" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-981">
                                 
    The Legendary Man Chapter 981
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-982" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-982?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 982
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-983" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-983?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 983
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-984" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-984?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 984
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-985" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-985?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 985
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-986" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-986?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 986
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-987" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-987?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 987
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-988" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-988?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 988
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-989" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-989?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 989
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-990" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-990?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 990
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-991" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-991?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 991
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-992" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-992">
                                 
    The Legendary Man Chapter 992
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-993" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-993">
                                 
    The Legendary Man Chapter 993
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-994" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-994?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 994
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-995" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-995">
                                 
    The Legendary Man Chapter 995
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-996" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-996">
                                 
    The Legendary Man Chapter 996
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-997" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-997">
                                 
    The Legendary Man Chapter 997
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-998" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-998">
                                 
    The Legendary Man Chapter 998
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-999" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-999?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 999
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1000" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1000?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1000
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1001" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1001">
                                 
    The Legendary Man Chapter 1001
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1002" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1002">
                                 
    The Legendary Man Chapter 1002
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1003" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1003">
                                 
    The Legendary Man Chapter 1003
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1004" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1004?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1004
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1005" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1005?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1005
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1006" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1006">
                                 
    The Legendary Man Chapter 1006
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1007" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1007">
                                 
    The Legendary Man Chapter 1007
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1008" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1008?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1008
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1009" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1009">
                                 
    The Legendary Man Chapter 1009
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1010" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1010?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1010
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1011" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1011?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1011
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1012" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1012">
                                 
    The Legendary Man Chapter 1012
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1013" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1013?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1013
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1014" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1014">
                                 
    The Legendary Man Chapter 1014
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1015" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1015">
                                 
    The Legendary Man Chapter 1015
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1016" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1016?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1016
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1017" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1017?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1017
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1018" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1018?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1018
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1019" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1019?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1019
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1020" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1020">
                                 
    The Legendary Man Chapter 1020
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1021" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1021?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1021
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1022" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1022">
                                 
    The Legendary Man Chapter 1022
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1023" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1023?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1023
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1024" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1024?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1024
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1025" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1025">
                                 
    The Legendary Man Chapter 1025
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1026" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1026?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1026
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1027" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1027">
                                 
    The Legendary Man Chapter 1027
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1028" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1028?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1028
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1029" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1029?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1029
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1030" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1030">
                                 
    The Legendary Man Chapter 1030
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1031" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1031?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1031
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1032" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1032">
                                 
    The Legendary Man Chapter 1032
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1033" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1033?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1033
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1034" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1034?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1034
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1035" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1035">
                                 
    The Legendary Man Chapter 1035
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1036" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1036?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1036
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1037" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1037?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1037
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1038" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1038?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1038
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1039" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1039?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1039
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1040" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1040?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1040
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1041" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1041">
                                 
    The Legendary Man Chapter 1041
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1042" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1042?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1042
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1043" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1043?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1043
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1044" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1044?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1044
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1045" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1045?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1045
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1046" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1046?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1046
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1047" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1047?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1047
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1048" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1048">
                                 
    The Legendary Man Chapter 1048
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1049" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1049?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1049
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1050" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1050?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1050
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1051" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1051?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1051
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1052" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1052?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1052
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1053" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1053?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1053
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1054" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1054?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1054
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1055" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1055?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1055
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1056" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1056?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1056
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1057" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1057?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1057
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1058" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1058?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1058
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1059" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1059?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1059
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1060" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1060">
                                 
    The Legendary Man Chapter 1060
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1061" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1061">
                                 
    The Legendary Man Chapter 1061
    
    </option>
    <option  chapter-id="the-legendary-man-chapter-1062" value="https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1062?subsite&#x3D;1">
                                 
    The Legendary Man Chapter 1062
    
    </option>
    <option  chapter-id="chapter-1063" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1063">
                                 
    Chapter 1063
    
    </option>
    <option  chapter-id="chapter-1064" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1064">
                                 
    Chapter 1064
    
    </option>
    <option  chapter-id="chapter-1065" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1065?subsite&#x3D;1">
                                 
    Chapter 1065
    
    </option>
    <option  chapter-id="chapter-1066" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1066?subsite&#x3D;1">
                                 
    Chapter 1066
    
    </option>
    <option  chapter-id="chapter-1067" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1067?subsite&#x3D;1">
                                 
    Chapter 1067
    
    </option>
    <option  chapter-id="chapter-1068" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1068?subsite&#x3D;1">
                                 
    Chapter 1068
    
    </option>
    <option  chapter-id="chapter-1069" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1069?subsite&#x3D;1">
                                 
    Chapter 1069
    
    </option>
    <option  chapter-id="chapter-1070" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1070?subsite&#x3D;1">
                                 
    Chapter 1070
    
    </option>
    <option  chapter-id="chapter-1071" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1071">
                                 
    Chapter 1071
    
    </option>
    <option  chapter-id="chapter-1072" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1072?subsite&#x3D;1">
                                 
    Chapter 1072
    
    </option>
    <option  chapter-id="chapter-1073" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1073?subsite&#x3D;1">
                                 
    Chapter 1073
    
    </option>
    <option  chapter-id="chapter-1074" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1074?subsite&#x3D;1">
                                 
    Chapter 1074
    
    </option>
    <option  chapter-id="chapter-1075" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1075?subsite&#x3D;1">
                                 
    Chapter 1075
    
    </option>
    <option  chapter-id="chapter-1076" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1076?subsite&#x3D;1">
                                 
    Chapter 1076
    
    </option>
    <option  chapter-id="chapter-1077" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1077">
                                 
    Chapter 1077
    
    </option>
    <option  chapter-id="chapter-1078" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1078?subsite&#x3D;1">
                                 
    Chapter 1078
    
    </option>
    <option  chapter-id="chapter-1079" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1079">
                                 
    Chapter 1079
    
    </option>
    <option  chapter-id="chapter-1080" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1080?subsite&#x3D;1">
                                 
    Chapter 1080
    
    </option>
    <option  chapter-id="chapter-1081" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1081?subsite&#x3D;1">
                                 
    Chapter 1081
    
    </option>
    <option  chapter-id="chapter-1082" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1082?subsite&#x3D;1">
                                 
    Chapter 1082
    
    </option>
    <option  chapter-id="chapter-1083" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1083">
                                 
    Chapter 1083
    
    </option>
    <option  chapter-id="chapter-1084" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1084">
                                 
    Chapter 1084
    
    </option>
    <option  chapter-id="chapter-1085" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1085?subsite&#x3D;1">
                                 
    Chapter 1085
    
    </option>
    <option  chapter-id="chapter-1086" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1086">
                                 
    Chapter 1086
    
    </option>
    <option  chapter-id="chapter-1087" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1087?subsite&#x3D;1">
                                 
    Chapter 1087
    
    </option>
    <option  chapter-id="chapter-1088" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1088?subsite&#x3D;1">
                                 
    Chapter 1088
    
    </option>
    <option  chapter-id="chapter-1089" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1089?subsite&#x3D;1">
                                 
    Chapter 1089
    
    </option>
    <option  chapter-id="chapter-1090" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1090?subsite&#x3D;1">
                                 
    Chapter 1090
    
    </option>
    <option  chapter-id="chapter-1091" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1091">
                                 
    Chapter 1091
    
    </option>
    <option  chapter-id="chapter-1092" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1092?subsite&#x3D;1">
                                 
    Chapter 1092
    
    </option>
    <option  chapter-id="chapter-1093" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1093?subsite&#x3D;1">
                                 
    Chapter 1093
    
    </option>
    <option  chapter-id="chapter-1094" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1094">
                                 
    Chapter 1094
    
    </option>
    <option  chapter-id="chapter-1095" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1095?subsite&#x3D;1">
                                 
    Chapter 1095
    
    </option>
    <option  chapter-id="chapter-1096" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1096?subsite&#x3D;1">
                                 
    Chapter 1096
    
    </option>
    <option  chapter-id="chapter-1097" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1097?subsite&#x3D;1">
                                 
    Chapter 1097
    
    </option>
    <option  chapter-id="chapter-1098" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1098">
                                 
    Chapter 1098
    
    </option>
    <option  chapter-id="chapter-1099" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1099?subsite&#x3D;1">
                                 
    Chapter 1099
    
    </option>
    <option  chapter-id="chapter-1100" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1100?subsite&#x3D;1">
                                 
    Chapter 1100
    
    </option>
    <option  chapter-id="chapter-1101" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1101?subsite&#x3D;1">
                                 
    Chapter 1101
    
    </option>
    <option  chapter-id="chapter-1102" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1102">
                                 
    Chapter 1102
    
    </option>
    <option  chapter-id="chapter-1103" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1103">
                                 
    Chapter 1103
    
    </option>
    <option  chapter-id="chapter-1104" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1104?subsite&#x3D;1">
                                 
    Chapter 1104
    
    </option>
    <option  chapter-id="chapter-1105" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1105">
                                 
    Chapter 1105
    
    </option>
    <option  chapter-id="chapter-1106" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1106?subsite&#x3D;1">
                                 
    Chapter 1106
    
    </option>
    <option  chapter-id="chapter-1107" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1107">
                                 
    Chapter 1107
    
    </option>
    <option  chapter-id="chapter-1108" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1108?subsite&#x3D;1">
                                 
    Chapter 1108
    
    </option>
    <option  chapter-id="chapter-1109" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1109?subsite&#x3D;1">
                                 
    Chapter 1109
    
    </option>
    <option  chapter-id="chapter-1110" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1110?subsite&#x3D;1">
                                 
    Chapter 1110
    
    </option>
    <option  chapter-id="chapter-1111" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1111">
                                 
    Chapter 1111
    
    </option>
    <option  chapter-id="chapter-1112" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1112">
                                 
    Chapter 1112
    
    </option>
    <option  chapter-id="chapter-1113" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1113?subsite&#x3D;1">
                                 
    Chapter 1113
    
    </option>
    <option  chapter-id="chapter-1114" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1114">
                                 
    Chapter 1114
    
    </option>
    <option  chapter-id="chapter-1115" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1115?subsite&#x3D;1">
                                 
    Chapter 1115
    
    </option>
    <option  chapter-id="chapter-1116" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1116">
                                 
    Chapter 1116
    
    </option>
    <option  chapter-id="chapter-1117" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1117">
                                 
    Chapter 1117
    
    </option>
    <option  chapter-id="chapter-1118" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1118">
                                 
    Chapter 1118
    
    </option>
    <option  chapter-id="chapter-1119" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1119">
                                 
    Chapter 1119
    
    </option>
    <option  chapter-id="chapter-1120" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1120?subsite&#x3D;1">
                                 
    Chapter 1120
    
    </option>
    <option  chapter-id="chapter-1121" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1121?subsite&#x3D;1">
                                 
    Chapter 1121
    
    </option>
    <option  chapter-id="chapter-1122" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1122?subsite&#x3D;1">
                                 
    Chapter 1122
    
    </option>
    <option  chapter-id="chapter-1123" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1123?subsite&#x3D;1">
                                 
    Chapter 1123
    
    </option>
    <option  chapter-id="chapter-1124" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1124?subsite&#x3D;1">
                                 
    Chapter 1124
    
    </option>
    <option  chapter-id="chapter-1125" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1125?subsite&#x3D;1">
                                 
    Chapter 1125
    
    </option>
    <option  chapter-id="chapter-1126" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1126?subsite&#x3D;1">
                                 
    Chapter 1126
    
    </option>
    <option  chapter-id="chapter-1127" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1127">
                                 
    Chapter 1127
    
    </option>
    <option  chapter-id="chapter-1128" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1128?subsite&#x3D;1">
                                 
    Chapter 1128
    
    </option>
    <option  chapter-id="chapter-1129" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1129?subsite&#x3D;1">
                                 
    Chapter 1129
    
    </option>
    <option  chapter-id="chapter-1130" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1130?subsite&#x3D;1">
                                 
    Chapter 1130
    
    </option>
    <option  chapter-id="chapter-1131" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1131?subsite&#x3D;1">
                                 
    Chapter 1131
    
    </option>
    <option  chapter-id="chapter-1132" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1132">
                                 
    Chapter 1132
    
    </option>
    <option  chapter-id="chapter-1133" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1133?subsite&#x3D;1">
                                 
    Chapter 1133
    
    </option>
    <option  chapter-id="chapter-1134" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1134">
                                 
    Chapter 1134
    
    </option>
    <option  chapter-id="chapter-1135" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1135?subsite&#x3D;1">
                                 
    Chapter 1135
    
    </option>
    <option  chapter-id="chapter-1136" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1136?subsite&#x3D;1">
                                 
    Chapter 1136
    
    </option>
    <option  chapter-id="chapter-1137" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1137?subsite&#x3D;1">
                                 
    Chapter 1137
    
    </option>
    <option  chapter-id="chapter-1138" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1138">
                                 
    Chapter 1138
    
    </option>
    <option  chapter-id="chapter-1139" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1139?subsite&#x3D;1">
                                 
    Chapter 1139
    
    </option>
    <option  chapter-id="chapter-1140" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1140?subsite&#x3D;1">
                                 
    Chapter 1140
    
    </option>
    <option  chapter-id="chapter-1141" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1141?subsite&#x3D;1">
                                 
    Chapter 1141
    
    </option>
    <option  chapter-id="chapter-1142" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1142">
                                 
    Chapter 1142
    
    </option>
    <option  chapter-id="chapter-1143" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1143?subsite&#x3D;1">
                                 
    Chapter 1143
    
    </option>
    <option  chapter-id="chapter-1144" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1144?subsite&#x3D;1">
                                 
    Chapter 1144
    
    </option>
    <option  chapter-id="chapter-1145" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1145?subsite&#x3D;1">
                                 
    Chapter 1145
    
    </option>
    <option  chapter-id="chapter-1146" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1146?subsite&#x3D;1">
                                 
    Chapter 1146
    
    </option>
    <option  chapter-id="chapter-1147" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1147">
                                 
    Chapter 1147
    
    </option>
    <option  chapter-id="chapter-1148" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1148">
                                 
    Chapter 1148
    
    </option>
    <option  chapter-id="chapter-1150" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1150">
                                 
    Chapter 1150
    
    </option>
    <option  chapter-id="chapter-1151" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1151?subsite&#x3D;1">
                                 
    Chapter 1151
    
    </option>
    <option  chapter-id="chapter-1152" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1152?subsite&#x3D;1">
                                 
    Chapter 1152
    
    </option>
    <option  chapter-id="chapter-1153" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1153?subsite&#x3D;1">
                                 
    Chapter 1153
    
    </option>
    <option  chapter-id="chapter-1154" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1154?subsite&#x3D;1">
                                 
    Chapter 1154
    
    </option>
    <option  chapter-id="chapter-1155" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1155">
                                 
    Chapter 1155
    
    </option>
    <option  chapter-id="chapter-1156" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1156?subsite&#x3D;1">
                                 
    Chapter 1156
    
    </option>
    <option  chapter-id="chapter-1157" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1157">
                                 
    Chapter 1157
    
    </option>
    <option  chapter-id="chapter-1158" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1158">
                                 
    Chapter 1158
    
    </option>
    <option  chapter-id="chapter-1159" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1159?subsite&#x3D;1">
                                 
    Chapter 1159
    
    </option>
    <option  chapter-id="chapter-1160" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1160?subsite&#x3D;1">
                                 
    Chapter 1160
    
    </option>
    <option  chapter-id="chapter-1161" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1161?subsite&#x3D;1">
                                 
    Chapter 1161
    
    </option>
    <option  chapter-id="chapter-1162" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1162?subsite&#x3D;1">
                                 
    Chapter 1162
    
    </option>
    <option  chapter-id="chapter-1163" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1163?subsite&#x3D;1">
                                 
    Chapter 1163
    
    </option>
    <option  chapter-id="chapter-1164" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1164?subsite&#x3D;1">
                                 
    Chapter 1164
    
    </option>
    <option  chapter-id="chapter-1165" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1165?subsite&#x3D;1">
                                 
    Chapter 1165
    
    </option>
    <option  chapter-id="chapter-1166" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1166?subsite&#x3D;1">
                                 
    Chapter 1166
    
    </option>
    <option  chapter-id="chapter-1167" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1167">
                                 
    Chapter 1167
    
    </option>
    <option  chapter-id="chapter-1168" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1168?subsite&#x3D;1">
                                 
    Chapter 1168
    
    </option>
    <option  chapter-id="chapter-1169" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1169">
                                 
    Chapter 1169
    
    </option>
    <option  chapter-id="chapter-1170" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1170?subsite&#x3D;1">
                                 
    Chapter 1170
    
    </option>
    <option  chapter-id="chapter-1171" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1171?subsite&#x3D;1">
                                 
    Chapter 1171
    
    </option>
    <option  chapter-id="chapter-1172" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1172">
                                 
    Chapter 1172
    
    </option>
    <option  chapter-id="chapter-1173" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1173?subsite&#x3D;1">
                                 
    Chapter 1173
    
    </option>
    <option  chapter-id="chapter-1174" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1174?subsite&#x3D;1">
                                 
    Chapter 1174
    
    </option>
    <option  chapter-id="chapter-1175" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1175">
                                 
    Chapter 1175
    
    </option>
    <option  chapter-id="chapter-1176" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1176?subsite&#x3D;1">
                                 
    Chapter 1176
    
    </option>
    <option  chapter-id="chapter-1177" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1177">
                                 
    Chapter 1177
    
    </option>
    <option  chapter-id="chapter-1178" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1178?subsite&#x3D;1">
                                 
    Chapter 1178
    
    </option>
    <option  chapter-id="chapter-1179" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1179?subsite&#x3D;1">
                                 
    Chapter 1179
    
    </option>
    <option  chapter-id="chapter-1180" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1180?subsite&#x3D;1">
                                 
    Chapter 1180
    
    </option>
    <option  chapter-id="chapter-1181" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1181">
                                 
    Chapter 1181
    
    </option>
    <option  chapter-id="chapter-1182" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1182">
                                 
    Chapter 1182
    
    </option>
    <option  chapter-id="chapter-1183" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1183">
                                 
    Chapter 1183
    
    </option>
    <option  chapter-id="chapter-1184" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1184">
                                 
    Chapter 1184
    
    </option>
    <option  chapter-id="chapter-1185" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1185?subsite&#x3D;1">
                                 
    Chapter 1185
    
    </option>
    <option  chapter-id="chapter-1186" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1186?subsite&#x3D;1">
                                 
    Chapter 1186
    
    </option>
    <option  chapter-id="chapter-1187" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1187">
                                 
    Chapter 1187
    
    </option>
    <option  chapter-id="chapter-1188" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1188?subsite&#x3D;1">
                                 
    Chapter 1188
    
    </option>
    <option  chapter-id="chapter-1189" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1189?subsite&#x3D;1">
                                 
    Chapter 1189
    
    </option>
    <option  chapter-id="chapter-1190" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1190">
                                 
    Chapter 1190
    
    </option>
    <option  chapter-id="chapter-1191" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1191?subsite&#x3D;1">
                                 
    Chapter 1191
    
    </option>
    <option  chapter-id="chapter-1192" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1192?subsite&#x3D;1">
                                 
    Chapter 1192
    
    </option>
    <option  chapter-id="chapter-1193" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1193?subsite&#x3D;1">
                                 
    Chapter 1193
    
    </option>
    <option  chapter-id="chapter-1194" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1194?subsite&#x3D;1">
                                 
    Chapter 1194
    
    </option>
    <option  chapter-id="chapter-1195" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1195?subsite&#x3D;1">
                                 
    Chapter 1195
    
    </option>
    <option  chapter-id="chapter-1196" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1196?subsite&#x3D;1">
                                 
    Chapter 1196
    
    </option>
    <option  chapter-id="chapter-1197" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1197">
                                 
    Chapter 1197
    
    </option>
    <option  chapter-id="chapter-1198" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1198">
                                 
    Chapter 1198
    
    </option>
    <option  chapter-id="chapter-1199" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1199?subsite&#x3D;1">
                                 
    Chapter 1199
    
    </option>
    <option  chapter-id="chapter-1200" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1200?subsite&#x3D;1">
                                 
    Chapter 1200
    
    </option>
    <option  chapter-id="chapter-1201" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1201?subsite&#x3D;1">
                                 
    Chapter 1201
    
    </option>
    <option  chapter-id="chapter-1202" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1202">
                                 
    Chapter 1202
    
    </option>
    <option  chapter-id="chapter-1203" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1203">
                                 
    Chapter 1203
    
    </option>
    <option  chapter-id="chapter-1204" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1204">
                                 
    Chapter 1204
    
    </option>
    <option  chapter-id="chapter-1205" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1205?subsite&#x3D;1">
                                 
    Chapter 1205
    
    </option>
    <option  chapter-id="chapter-1206" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1206">
                                 
    Chapter 1206
    
    </option>
    <option  chapter-id="chapter-1207" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1207?subsite&#x3D;1">
                                 
    Chapter 1207
    
    </option>
    <option  chapter-id="chapter-1208" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1208?subsite&#x3D;1">
                                 
    Chapter 1208
    
    </option>
    <option  chapter-id="chapter-1209" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1209?subsite&#x3D;1">
                                 
    Chapter 1209
    
    </option>
    <option  chapter-id="chapter-1210" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1210">
                                 
    Chapter 1210
    
    </option>
    <option  chapter-id="chapter-1211" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1211?subsite&#x3D;1">
                                 
    Chapter 1211
    
    </option>
    <option  chapter-id="chapter-1212" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1212?subsite&#x3D;1">
                                 
    Chapter 1212
    
    </option>
    <option  chapter-id="chapter-1213" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1213?subsite&#x3D;1">
                                 
    Chapter 1213
    
    </option>
    <option  chapter-id="chapter-1214" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1214?subsite&#x3D;1">
                                 
    Chapter 1214
    
    </option>
    <option  chapter-id="chapter-1215" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1215">
                                 
    Chapter 1215
    
    </option>
    <option  chapter-id="chapter-1216" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1216">
                                 
    Chapter 1216
    
    </option>
    <option  chapter-id="chapter-1217" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1217?subsite&#x3D;1">
                                 
    Chapter 1217
    
    </option>
    <option  chapter-id="chapter-1218" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1218?subsite&#x3D;1">
                                 
    Chapter 1218
    
    </option>
    <option  chapter-id="chapter-1219" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1219">
                                 
    Chapter 1219
    
    </option>
    <option  chapter-id="chapter-1220" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1220">
                                 
    Chapter 1220
    
    </option>
    <option  chapter-id="chapter-1221" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1221">
                                 
    Chapter 1221
    
    </option>
    <option  chapter-id="chapter-1222" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1222">
                                 
    Chapter 1222
    
    </option>
    <option  chapter-id="chapter-1223" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1223">
                                 
    Chapter 1223
    
    </option>
    <option  chapter-id="chapter-1224" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1224">
                                 
    Chapter 1224
    
    </option>
    <option  chapter-id="chapter-1225" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1225?subsite&#x3D;1">
                                 
    Chapter 1225
    
    </option>
    <option  chapter-id="chapter-1226" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1226">
                                 
    Chapter 1226
    
    </option>
    <option  chapter-id="chapter-1227" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1227?subsite&#x3D;1">
                                 
    Chapter 1227
    
    </option>
    <option  chapter-id="chapter-1228" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1228?subsite&#x3D;1">
                                 
    Chapter 1228
    
    </option>
    <option  chapter-id="chapter-1229" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1229?subsite&#x3D;1">
                                 
    Chapter 1229
    
    </option>
    <option  chapter-id="chapter-1230" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1230?subsite&#x3D;1">
                                 
    Chapter 1230
    
    </option>
    <option  chapter-id="chapter-1231" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1231">
                                 
    Chapter 1231
    
    </option>
    <option  chapter-id="chapter-1232" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1232">
                                 
    Chapter 1232
    
    </option>
    <option  chapter-id="chapter-1233" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1233">
                                 
    Chapter 1233
    
    </option>
    <option  chapter-id="chapter-1234" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1234">
                                 
    Chapter 1234
    
    </option>
    <option  chapter-id="chapter-1235" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1235">
                                 
    Chapter 1235
    
    </option>
    <option  chapter-id="chapter-1236" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1236?subsite&#x3D;1">
                                 
    Chapter 1236
    
    </option>
    <option  chapter-id="chapter-1237" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1237?subsite&#x3D;1">
                                 
    Chapter 1237
    
    </option>
    <option  chapter-id="chapter-1238" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1238?subsite&#x3D;1">
                                 
    Chapter 1238
    
    </option>
    <option  chapter-id="chapter-1239" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1239?subsite&#x3D;1">
                                 
    Chapter 1239
    
    </option>
    <option  chapter-id="chapter-1240" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1240?subsite&#x3D;1">
                                 
    Chapter 1240
    
    </option>
    <option  chapter-id="chapter-1241" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1241">
                                 
    Chapter 1241
    
    </option>
    <option  chapter-id="chapter-1245" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1245?subsite&#x3D;1">
                                 
    Chapter 1245
    
    </option>
    <option  chapter-id="chapter-1246" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1246?subsite&#x3D;1">
                                 
    Chapter 1246
    
    </option>
    <option  chapter-id="chapter-1247" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1247">
                                 
    Chapter 1247
    
    </option>
    <option  chapter-id="chapter-1248" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1248">
                                 
    Chapter 1248
    
    </option>
    <option  chapter-id="chapter-1249" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1249?subsite&#x3D;1">
                                 
    Chapter 1249
    
    </option>
    <option  chapter-id="chapter-1250" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1250">
                                 
    Chapter 1250
    
    </option>
    <option  chapter-id="chapter-1251" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1251">
                                 
    Chapter 1251
    
    </option>
    <option  chapter-id="chapter-1252" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1252">
                                 
    Chapter 1252
    
    </option>
    <option  chapter-id="chapter-1253" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1253">
                                 
    Chapter 1253
    
    </option>
    <option  chapter-id="chapter-1254" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1254?subsite&#x3D;1">
                                 
    Chapter 1254
    
    </option>
    <option  chapter-id="chapter-1255" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1255">
                                 
    Chapter 1255
    
    </option>
    <option  chapter-id="chapter-1256" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1256">
                                 
    Chapter 1256
    
    </option>
    <option  chapter-id="chapter-1257" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1257">
                                 
    Chapter 1257
    
    </option>
    <option  chapter-id="chapter-1258" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1258">
                                 
    Chapter 1258
    
    </option>
    <option  chapter-id="chapter-1259" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1259?subsite&#x3D;1">
                                 
    Chapter 1259
    
    </option>
    <option  chapter-id="chapter-1260" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1260?subsite&#x3D;1">
                                 
    Chapter 1260
    
    </option>
    <option  chapter-id="chapter-1261" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1261">
                                 
    Chapter 1261
    
    </option>
    <option  chapter-id="chapter-1262" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1262?subsite&#x3D;1">
                                 
    Chapter 1262
    
    </option>
    <option  chapter-id="chapter-1263" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1263?subsite&#x3D;1">
                                 
    Chapter 1263
    
    </option>
    <option  chapter-id="chapter-1264" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1264?subsite&#x3D;1">
                                 
    Chapter 1264
    
    </option>
    <option  chapter-id="chapter-1265" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1265?subsite&#x3D;1">
                                 
    Chapter 1265
    
    </option>
    <option  chapter-id="chapter-1266" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1266?subsite&#x3D;1">
                                 
    Chapter 1266
    
    </option>
    <option  chapter-id="chapter-1267" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1267?subsite&#x3D;1">
                                 
    Chapter 1267
    
    </option>
    <option  chapter-id="chapter-1268" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1268?subsite&#x3D;1">
                                 
    Chapter 1268
    
    </option>
    <option  chapter-id="chapter-1269" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1269?subsite&#x3D;1">
                                 
    Chapter 1269
    
    </option>
    <option  chapter-id="chapter-1270" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1270?subsite&#x3D;1">
                                 
    Chapter 1270
    
    </option>
    <option  chapter-id="chapter-1271" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1271">
                                 
    Chapter 1271
    
    </option>
    <option  chapter-id="chapter-1272" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1272">
                                 
    Chapter 1272
    
    </option>
    <option  chapter-id="chapter-1273" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1273">
                                 
    Chapter 1273
    
    </option>
    <option  chapter-id="chapter-1274" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1274?subsite&#x3D;1">
                                 
    Chapter 1274
    
    </option>
    <option  chapter-id="chapter-1275" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1275?subsite&#x3D;1">
                                 
    Chapter 1275
    
    </option>
    <option  chapter-id="chapter-1276" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1276">
                                 
    Chapter 1276
    
    </option>
    <option  chapter-id="chapter-1277" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1277?subsite&#x3D;1">
                                 
    Chapter 1277
    
    </option>
    <option  chapter-id="chapter-1278" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1278?subsite&#x3D;1">
                                 
    Chapter 1278
    
    </option>
    <option  chapter-id="chapter-1279" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1279?subsite&#x3D;1">
                                 
    Chapter 1279
    
    </option>
    <option  chapter-id="chapter-1280" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1280">
                                 
    Chapter 1280
    
    </option>
    <option  chapter-id="chapter-1281" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1281?subsite&#x3D;1">
                                 
    Chapter 1281
    
    </option>
    <option  chapter-id="chapter-1282" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1282?subsite&#x3D;1">
                                 
    Chapter 1282
    
    </option>
    <option  chapter-id="chapter-1283" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1283">
                                 
    Chapter 1283
    
    </option>
    <option  chapter-id="chapter-1284" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1284?subsite&#x3D;1">
                                 
    Chapter 1284
    
    </option>
    <option  chapter-id="chapter-1285" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1285?subsite&#x3D;1">
                                 
    Chapter 1285
    
    </option>
    <option  chapter-id="chapter-1286" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1286?subsite&#x3D;1">
                                 
    Chapter 1286
    
    </option>
    <option  chapter-id="chapter-1287" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1287?subsite&#x3D;1">
                                 
    Chapter 1287
    
    </option>
    <option  chapter-id="chapter-1288" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1288?subsite&#x3D;1">
                                 
    Chapter 1288
    
    </option>
    <option  chapter-id="chapter-1289" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1289?subsite&#x3D;1">
                                 
    Chapter 1289
    
    </option>
    <option  chapter-id="chapter-1290" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1290?subsite&#x3D;1">
                                 
    Chapter 1290
    
    </option>
    <option  chapter-id="chapter-1291" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1291?subsite&#x3D;1">
                                 
    Chapter 1291
    
    </option>
    <option  chapter-id="chapter-1292" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1292?subsite&#x3D;1">
                                 
    Chapter 1292
    
    </option>
    <option  chapter-id="chapter-1293" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1293">
                                 
    Chapter 1293
    
    </option>
    <option  chapter-id="chapter-1294" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1294?subsite&#x3D;1">
                                 
    Chapter 1294
    
    </option>
    <option  chapter-id="chapter-1295" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1295?subsite&#x3D;1">
                                 
    Chapter 1295
    
    </option>
    <option  chapter-id="chapter-1296" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1296?subsite&#x3D;1">
                                 
    Chapter 1296
    
    </option>
    <option  chapter-id="chapter-1297" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1297?subsite&#x3D;1">
                                 
    Chapter 1297
    
    </option>
    <option  chapter-id="chapter-1298" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1298">
                                 
    Chapter 1298
    
    </option>
    <option  chapter-id="chapter-1299" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1299?subsite&#x3D;1">
                                 
    Chapter 1299
    
    </option>
    <option  chapter-id="chapter-1300" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1300?subsite&#x3D;1">
                                 
    Chapter 1300
    
    </option>
    <option  chapter-id="chapter-1301" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1301?subsite&#x3D;1">
                                 
    Chapter 1301
    
    </option>
    <option  chapter-id="chapter-1302" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1302">
                                 
    Chapter 1302
    
    </option>
    <option  chapter-id="chapter-1303" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1303">
                                 
    Chapter 1303
    
    </option>
    <option  chapter-id="chapter-1304" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1304?subsite&#x3D;1">
                                 
    Chapter 1304
    
    </option>
    <option  chapter-id="chapter-1305" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1305">
                                 
    Chapter 1305
    
    </option>
    <option  chapter-id="chapter-1306" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1306?subsite&#x3D;1">
                                 
    Chapter 1306
    
    </option>
    <option  chapter-id="chapter-1307" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1307">
                                 
    Chapter 1307
    
    </option>
    <option  chapter-id="chapter-1308" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1308?subsite&#x3D;1">
                                 
    Chapter 1308
    
    </option>
    <option  chapter-id="chapter-1309" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1309?subsite&#x3D;1">
                                 
    Chapter 1309
    
    </option>
    <option  chapter-id="chapter-1310" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1310">
                                 
    Chapter 1310
    
    </option>
    <option  chapter-id="chapter-1311" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1311?subsite&#x3D;1">
                                 
    Chapter 1311
    
    </option>
    <option  chapter-id="chapter-1312" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1312?subsite&#x3D;1">
                                 
    Chapter 1312
    
    </option>
    <option  chapter-id="chapter-1313" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1313">
                                 
    Chapter 1313
    
    </option>
    <option  chapter-id="chapter-1314" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1314?subsite&#x3D;1">
                                 
    Chapter 1314
    
    </option>
    <option  chapter-id="chapter-1315" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1315?subsite&#x3D;1">
                                 
    Chapter 1315
    
    </option>
    <option  chapter-id="chapter-1316" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1316?subsite&#x3D;1">
                                 
    Chapter 1316
    
    </option>
    <option  chapter-id="chapter-1317" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1317">
                                 
    Chapter 1317
    
    </option>
    <option  chapter-id="chapter-1318" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1318?subsite&#x3D;1">
                                 
    Chapter 1318
    
    </option>
    <option  chapter-id="chapter-1319" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1319?subsite&#x3D;1">
                                 
    Chapter 1319
    
    </option>
    <option  chapter-id="chapter-1320" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1320?subsite&#x3D;1">
                                 
    Chapter 1320
    
    </option>
    <option  chapter-id="chapter-1321" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1321?subsite&#x3D;1">
                                 
    Chapter 1321
    
    </option>
    <option  chapter-id="chapter-1322" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1322">
                                 
    Chapter 1322
    
    </option>
    <option  chapter-id="chapter-1323" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1323?subsite&#x3D;1">
                                 
    Chapter 1323
    
    </option>
    <option  chapter-id="chapter-1324" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1324?subsite&#x3D;1">
                                 
    Chapter 1324
    
    </option>
    <option  chapter-id="chapter-1325" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1325?subsite&#x3D;1">
                                 
    Chapter 1325
    
    </option>
    <option  chapter-id="chapter-1326" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1326?subsite&#x3D;1">
                                 
    Chapter 1326
    
    </option>
    <option  chapter-id="chapter-1327" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1327">
                                 
    Chapter 1327
    
    </option>
    <option  chapter-id="chapter-1328" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1328?subsite&#x3D;1">
                                 
    Chapter 1328
    
    </option>
    <option  chapter-id="chapter-1329" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1329?subsite&#x3D;1">
                                 
    Chapter 1329
    
    </option>
    <option  chapter-id="chapter-1330" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1330?subsite&#x3D;1">
                                 
    Chapter 1330
    
    </option>
    <option  chapter-id="chapter-1331" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1331">
                                 
    Chapter 1331
    
    </option>
    <option  chapter-id="chapter-1332" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1332?subsite&#x3D;1">
                                 
    Chapter 1332
    
    </option>
    <option  chapter-id="chapter-1333" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1333?subsite&#x3D;1">
                                 
    Chapter 1333
    
    </option>
    <option  chapter-id="chapter-1334" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1334?subsite&#x3D;1">
                                 
    Chapter 1334
    
    </option>
    <option  chapter-id="chapter-1335" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1335?subsite&#x3D;1">
                                 
    Chapter 1335
    
    </option>
    <option  chapter-id="chapter-1336" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1336">
                                 
    Chapter 1336
    
    </option>
    <option  chapter-id="chapter-1337" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1337">
                                 
    Chapter 1337
    
    </option>
    <option  chapter-id="chapter-1338" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1338?subsite&#x3D;1">
                                 
    Chapter 1338
    
    </option>
    <option  chapter-id="chapter-1339" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1339?subsite&#x3D;1">
                                 
    Chapter 1339
    
    </option>
    <option  chapter-id="chapter-1340" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1340">
                                 
    Chapter 1340
    
    </option>
    <option  chapter-id="chapter-1341" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1341?subsite&#x3D;1">
                                 
    Chapter 1341
    
    </option>
    <option  chapter-id="chapter-1342" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1342?subsite&#x3D;1">
                                 
    Chapter 1342
    
    </option>
    <option  chapter-id="chapter-1343" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1343">
                                 
    Chapter 1343
    
    </option>
    <option  chapter-id="chapter-1344" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1344?subsite&#x3D;1">
                                 
    Chapter 1344
    
    </option>
    <option  chapter-id="chapter-1345" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1345?subsite&#x3D;1">
                                 
    Chapter 1345
    
    </option>
    <option  chapter-id="chapter-1346" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1346?subsite&#x3D;1">
                                 
    Chapter 1346
    
    </option>
    <option  chapter-id="chapter-1347" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1347?subsite&#x3D;1">
                                 
    Chapter 1347
    
    </option>
    <option  chapter-id="chapter-1348" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1348?subsite&#x3D;1">
                                 
    Chapter 1348
    
    </option>
    <option  chapter-id="chapter-1349" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1349?subsite&#x3D;1">
                                 
    Chapter 1349
    
    </option>
    <option  chapter-id="chapter-1350" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1350">
                                 
    Chapter 1350
    
    </option>
    <option  chapter-id="chapter-1351" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1351?subsite&#x3D;1">
                                 
    Chapter 1351
    
    </option>
    <option  chapter-id="chapter-1352" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1352">
                                 
    Chapter 1352
    
    </option>
    <option  chapter-id="chapter-1353" value="https://noveldrama.org/noveldrama/the-legendary-man/chapter-1353">
                                 
    Chapter 1353
    
    </option>
</select>
</body>

</html>
"""


# Extract URLs
urls = extract_urls_from_html(html_response)
copy_to_clipboard(urls)

print("Done!")
