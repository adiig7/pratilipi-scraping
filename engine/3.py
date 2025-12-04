import requests
import time
import json
import urllib.parse
import os
import sys

# Import the new multi-file checkpoint utilities
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.checkpoint_utils import (
    save_checkpoint_compat as save_checkpoint,
    load_checkpoint_compat as load_checkpoint,
    clear_checkpoint_compat as clear_checkpoint,
    get_file_id_from_script_name,
)

STORIES = [
    {
        "series_name": "The Legendary Man",
        "chapter_links": [
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-1?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-2",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-3",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-4",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-5",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-6",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-7?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-8?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-9?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-10?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-11?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-12",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-13?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-14",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-15",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-16?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-17",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-18",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-19",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-20",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-21?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-22?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-23?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-24",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-25?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-26?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-27?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-28?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-29?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-30?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-31?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-32?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-33?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-34?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-novel-chapter-35?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-36?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-37",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-38",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-39",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-40",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-41?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-42?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-43?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-44?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-45",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-46",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-47",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-48",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-49",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-50?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-51?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-52",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-53?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-54",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-55?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-56",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-57",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-58",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-59",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-60?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-61?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-62?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-63?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-64",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-65?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-66",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-67",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-68",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-69",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-70",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-71",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-72",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-73-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-74-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-75-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-76-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-77-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-78-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-79-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-80-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-81-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-82-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-83-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-84-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-85-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-86-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-87-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-88-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-89-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-90-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-91-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-92-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-93-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-94-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-95-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-96-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-97-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-98-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-99-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-100-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-101-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-102-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-103-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-104-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-105-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-106-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-107-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-108-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-109-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-110-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-111-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-112-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-113-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-114-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-115-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-116-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-117-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-118-read-online",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-119-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-120-read-online?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-121",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-122?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-123?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-124?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-125",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-126",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-127",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-128",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-129?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-130?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-131?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-132?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-133?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-134",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-135?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-136",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-137?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-138?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-139?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-140",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-141?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-142?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-143?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-144?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-145",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-146?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-147?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-148",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-149",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-150",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-151",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-152?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-153",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-154?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-155",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-156",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-157",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-158",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-159?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-160",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-161?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-162?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-163?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-164",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-165",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-166",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-167",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-168",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-169?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-170?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-171?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-172?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-173",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-174",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-175",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-176",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-177?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-178",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-179",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-180",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-181?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-182",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-183",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-184?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-185?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-186?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-187?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-188?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-189?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-190",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-191",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-192",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-193?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-194",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-195?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-196?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-197?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-198",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-199?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-200",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-201",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-202?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-203",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-204?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-205",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-206",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-207?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-208?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-209",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-210?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-211",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-212",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-213",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-214",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-215",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-216?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-217",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-218",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-219?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-220?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-221",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-222",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-223",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-224?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-225",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-226",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-227",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-228",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-229",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-230?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-231?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-232?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-233?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-234?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-235",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-236",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-237",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-238",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-239",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-240?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-241?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-242?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-243",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-244?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-245?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-246?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-247",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-248",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-249",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-250",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-251",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-252",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-253",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-254",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-255",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-256",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-257",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-258",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-259",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-260?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-261",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-262",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-263",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-264",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-265",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-266",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-267",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-268",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-269",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-270?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-271",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-272?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-273",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-274",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-275",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-276",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-277",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-278",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-279?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-280",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-281",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-282?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-283",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-284",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-285?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-286",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-287?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-288",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-289?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-290",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-291",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-292",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-293",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-294",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-295?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-296",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-297?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-298",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-299",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-300?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-301",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-302?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-303",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-304",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-305",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-306?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-307?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-308?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-309",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-310",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-311?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-312?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-313?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-314?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-315?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-316?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-317?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-318",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-319?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-320?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-321",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-322",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-323",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-324",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-325",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-326",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-327",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-328?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-329",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-330",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-331",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-332?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-333?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-334?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-335?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-336?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-337?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-338?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-339?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-340",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-341",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-342?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-343?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-344?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-345?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-346",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-347?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-348",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-349?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-350?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-351",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-352",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-353?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-354?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-355?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-356",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-357?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-358?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-359",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-360",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-361?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-362?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-363?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-364?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-365?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-366",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-367?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-368",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-369",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-370",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-371",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-372",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-373?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-374",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-375",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-376",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-377",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-378",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-379?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-380",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-381?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-382?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-383",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-384?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-385?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-386?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-387?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-388?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-389?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-390",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-391?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-392",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-393",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-394",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-395",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-396",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-397",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-398?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-399?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-400",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-401?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-402",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-403",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-404?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-405?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-406?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-407",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-408?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-409?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-410?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-411?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-412",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-413?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-414?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-415",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-416",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-417",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-418",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-419",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-420",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-421",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-422?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-423?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-424",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-425",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-426?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-427?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-428",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-429",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-430",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-431",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-432",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-433?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-434?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-435?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-436?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-437",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-438?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-439?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-440",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-441",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-442?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-443",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-444",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-445",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-446?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-447",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-448",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-449",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-450",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-451",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-452",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-453",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-454?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-455?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-456?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-457?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-458?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-459?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-460?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-461",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-462",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-463?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-464?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-465",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-466",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-467",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-468?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-469",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-470",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-471?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-472?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-473",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-474?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-475?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-476?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-477?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-478",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-479",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-480",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-481?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-482",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-483",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-484",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-485?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-486?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-487",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-488",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-489",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-490?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-491",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-492?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-493",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-494",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-495",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-496?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-497",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-498?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-499",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-500",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-501",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-502?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-503",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-504",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-505?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-506",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-507?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-508?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-509",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-510",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-511?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-512?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-513?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-514?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-515?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-516?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-517",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-518",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-519",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-520?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-521?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-522",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-523",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-524?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-525",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-526?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-527?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-528?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-529?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-530?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-531?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-532",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-533?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-534",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-535",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-536",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-537?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-538",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-539?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-540?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-541",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-542",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-543?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-544",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-545?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-546?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-547",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-548",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-549",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-550?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-551",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-552?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-553",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-554",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-555?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-556",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-557?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-558?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-559?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-560",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-561",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-562?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-563?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-564",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-565",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-566?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-567?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-568",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-569?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-570?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-571",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-572?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-573",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-574",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-575?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-576",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-577",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-578",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-579?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-580",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-581",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-582",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-583?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-584?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-585",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-586?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-587?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-588",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-589",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-590?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-591?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-592?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-593?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-594",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-595?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-596",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-597",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-598?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-599",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-600?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-601",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-602",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-603",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-604",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-605",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-606?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-607",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-608",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-609?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-610?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-611?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-612?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-613",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-614",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-615?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-616?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-617?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-618?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-619?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-620",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-621?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-622",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-623?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-624",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-625?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-626",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-627",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-628?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-629",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-630?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-631?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-632?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-633?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-634-ascension",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-635-this-is-chanaea",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-636-fifty-miles?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-637?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-638",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-639",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-640?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-641?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-642?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-643",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-644?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-645?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-646?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-647?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-648?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-649?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-650?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-651",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-652",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-653?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-654?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-655",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-656?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-657?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-658",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-659",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-660",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-661?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-662",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-663?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-664?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-665",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-666",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-667?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-668?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-669",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-670?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-671",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-672?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-673?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-674?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-675?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-676?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-677?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-678",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-679?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-680?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-681?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-682?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-683",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-684",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-685",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-686",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-687?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-688?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-689?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-690?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-691?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-692",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-693?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-694",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-695",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-696",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-697",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-698",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-699?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-700?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-701?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-702",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-703",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-704?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-705?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-706",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-707?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-708?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-709?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-710?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-711?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-712",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-713",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-714?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-715?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-716",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-717",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-718?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-719",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-720?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-721?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-722?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-723",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-724",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-725",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-726?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-727",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-728?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-729?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-730?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-731",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-732?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-733?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-734",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-735?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-736?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-737?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-738?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-739",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-740?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-741",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-742?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-743",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-744",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-745",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-746",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-747",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-748",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-749?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-750?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-751?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-752?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-753?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-754",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-755?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-756?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-757",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-758?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-759",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-760",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-761",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-762",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-763",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-764?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-765?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-766?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-767?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-768",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-769?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-770?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-771?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-772?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-773?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-774",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-775?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-776?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-777?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-778?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-779?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-780?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-781",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-782?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-783",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-784",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-785",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-786?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-787",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-788?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-789?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-790?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-791",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-792?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-793",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-794",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-795?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-796",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-797?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-798?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-799",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-800?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-801?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-802?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-803",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-804?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-805?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-806",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-807",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-808?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-809?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-810?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-811?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-812?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-813",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-814",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-815",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-816?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-817?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-818?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-819",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-820",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-821",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-822",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-823",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-824",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-825",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-826",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-827",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-828",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-829?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-830",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-831?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-832?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-833?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-834?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-835?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-836",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-837?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-838?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-839",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-840?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-841?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-842",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-843",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-844?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-845",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-846?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-847?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-848?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-849",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-850?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-851?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-852?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-853",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-854?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-855",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-856?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-857?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-858",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-859?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-860",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-861?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-862?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-863?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-864",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-865?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-866?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-867?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-868?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-869?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-870?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-871?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-872",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-873",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-874",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-875?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-876",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-877",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-878",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-879?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-880",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-881",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-882?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-883?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-884?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-885?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-886?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-887",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-888?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-889?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-890",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-891?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-892",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-893?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-894?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-895",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-896?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-897?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-898?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-899?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-900?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-901?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-902?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-903?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-904?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-905?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-906?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-907?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-908",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-909?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-910",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-911?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-912?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-913?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-914?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-915",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-916?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-917?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-918?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-919",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-920?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-921?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-922?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-923",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-924?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-925",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-926?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-927?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-928?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-929?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-930?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-931?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-932?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-933?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-934?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-935?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-936?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-937",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-938?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-939?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-940?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-941?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-942?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-943?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-944?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-945?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-946?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-947?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-948?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-949?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-950",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-951?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-952",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-953",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-954?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-955?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-956?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-957?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-958",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-959",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-960?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-961?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-962?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-963?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-964?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-965",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-966?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-967",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-968",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-969",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-970",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-971?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-972",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-973?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-974",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-975",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-976?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-977?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-978",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-979",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-980",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-981",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-982?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-983?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-984?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-985?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-986?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-987?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-988?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-989?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-990?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-991?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-992",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-993",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-994?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-995",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-996",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-997",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-998",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-999?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1000?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1001",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1002",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1003",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1004?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1005?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1006",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1007",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1008?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1009",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1010?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1011?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1012",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1013?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1014",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1015",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1016?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1017?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1018?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1019?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1020",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1021?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1022",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1023?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1024?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1025",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1026?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1027",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1028?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1029?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1030",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1031?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1032",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1033?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1034?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1035",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1036?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1037?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1038?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1039?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1040?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1041",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1042?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1043?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1044?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1045?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1046?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1047?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1048",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1049?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1050?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1051?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1052?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1053?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1054?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1055?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1056?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1057?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1058?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1059?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1060",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1061",
            "https://noveldrama.org/noveldrama/the-legendary-man/the-legendary-man-chapter-1062?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1063",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1064",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1065?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1066?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1067?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1068?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1069?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1070?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1071",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1072?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1073?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1074?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1075?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1076?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1077",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1078?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1079",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1080?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1081?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1082?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1083",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1084",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1085?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1086",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1087?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1088?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1089?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1090?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1091",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1092?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1093?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1094",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1095?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1096?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1097?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1098",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1099?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1100?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1101?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1102",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1103",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1104?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1105",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1106?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1107",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1108?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1109?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1110?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1111",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1112",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1113?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1114",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1115?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1116",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1117",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1118",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1119",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1120?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1121?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1122?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1123?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1124?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1125?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1126?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1127",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1128?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1129?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1130?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1131?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1132",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1133?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1134",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1135?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1136?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1137?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1138",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1139?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1140?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1141?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1142",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1143?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1144?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1145?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1146?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1147",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1148",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1150",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1151?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1152?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1153?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1154?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1155",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1156?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1157",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1158",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1159?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1160?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1161?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1162?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1163?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1164?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1165?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1166?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1167",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1168?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1169",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1170?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1171?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1172",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1173?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1174?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1175",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1176?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1177",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1178?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1179?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1180?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1181",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1182",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1183",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1184",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1185?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1186?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1187",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1188?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1189?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1190",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1191?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1192?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1193?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1194?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1195?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1196?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1197",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1198",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1199?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1200?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1201?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1202",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1203",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1204",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1205?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1206",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1207?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1208?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1209?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1210",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1211?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1212?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1213?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1214?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1215",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1216",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1217?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1218?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1219",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1220",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1221",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1222",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1223",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1224",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1225?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1226",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1227?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1228?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1229?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1230?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1231",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1232",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1233",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1234",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1235",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1236?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1237?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1238?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1239?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1240?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1241",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1245?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1246?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1247",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1248",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1249?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1250",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1251",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1252",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1253",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1254?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1255",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1256",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1257",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1258",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1259?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1260?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1261",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1262?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1263?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1264?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1265?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1266?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1267?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1268?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1269?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1270?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1271",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1272",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1273",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1274?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1275?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1276",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1277?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1278?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1279?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1280",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1281?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1282?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1283",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1284?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1285?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1286?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1287?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1288?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1289?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1290?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1291?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1292?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1293",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1294?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1295?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1296?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1297?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1298",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1299?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1300?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1301?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1302",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1303",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1304?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1305",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1306?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1307",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1308?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1309?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1310",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1311?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1312?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1313",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1314?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1315?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1316?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1317",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1318?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1319?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1320?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1321?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1322",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1323?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1324?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1325?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1326?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1327",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1328?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1329?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1330?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1331",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1332?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1333?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1334?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1335?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1336",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1337",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1338?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1339?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1340",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1341?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1342?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1343",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1344?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1345?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1346?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1347?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1348?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1349?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1350",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1351?subsite&#x3D;1",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1352",
            "https://noveldrama.org/noveldrama/the-legendary-man/chapter-1353",
        ],
    }
]

# Local Content Extractor API Configuration
LOCAL_API_URL = "http://localhost:5002/extract-body-content"
LOCAL_API_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
}

# Multi-file checkpoint system is now handled by core.checkpoint_utils
# File ID is automatically determined from script name (2.py -> file_id="2")


def extract_chapter_text_local_api(chapter_url, timeout=30, max_retries=20):
    """Extract text using local content extractor API with retry logic"""
    for attempt in range(max_retries):
        try:
            payload = {"url": chapter_url}

            response = requests.post(
                LOCAL_API_URL,
                headers=LOCAL_API_HEADERS,
                json=payload,
                timeout=timeout,
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" and data.get("content"):
                    content = data["content"]
                    if content and content.strip():
                        if attempt > 0:
                            print(f"    ✓ Local API succeeded on attempt {attempt + 1}")
                        return content.strip()
                else:
                    error_msg = data.get("error", "Unknown error")
                    print(f"    Local API returned error: {error_msg}")
                    if attempt < max_retries - 1:
                        print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                        time.sleep(2)  # Wait 2 seconds before retry
                        continue
                    return ""
            else:
                print(
                    f"    Local API request failed with status {response.status_code}"
                )
                if attempt < max_retries - 1:
                    print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                    time.sleep(2)  # Wait 2 seconds before retry
                    continue
                return ""

        except requests.exceptions.ConnectionError:
            print(f"    Connection error - Local API not available at {LOCAL_API_URL}")
            print(
                f"    Make sure your local content extractor API is running on port 5000"
            )
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except requests.exceptions.Timeout:
            print(f"    Local API request timed out for {chapter_url}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except requests.exceptions.RequestException as e:
            print(f"    Local API request error for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except Exception as e:
            print(
                f"    Unexpected error in local API extraction for {chapter_url}: {str(e)}"
            )
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""

    print(f"    All {max_retries} local API attempts failed for {chapter_url}")
    return ""


def extract_chapter_text(chapter_url, chapter_num):
    """Extract text from a chapter using local content extractor API"""
    print(f"  Trying local content extractor API for chapter {chapter_num}")

    # Try local API extraction
    api_text = extract_chapter_text_local_api(chapter_url)
    if api_text.strip():
        print(f"  ✓ Local API succeeded")
        return api_text, "Local API"

    print(f"  ✗ Extraction failed (local API)")
    return "", "Failed"


def process_single_story(
    chapter_links,
    series_name,
    start_chapter_index=0,
    all_stats=None,
    total_start_time=None,
    story_index=0,
):
    """Process a single story and return statistics (no Selenium)"""
    print(f"\n{'='*80}")
    print(f"📚 Starting extraction for: {series_name}")
    print(f"📖 Total chapters: {len(chapter_links)}")
    if start_chapter_index > 0:
        print(f"🔄 Resuming from chapter {start_chapter_index + 1}")
    print(f"{'='*80}")

    print(f"Processing {len(chapter_links)} chapter links")

    # Create output filename based on series name
    output_file = (
        f"{series_name.lower().replace(' ', '_').replace('-', '_')}_chapters.txt"
    )

    # Create the file if it doesn't exist or append if resuming
    if start_chapter_index == 0:
        # Starting fresh - create new file
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"# {series_name} - Extracted Chapters\n\n")

    # If resuming, we don't recreate the file - it should already exist

    successful_extractions = 0
    failed_extractions = 0
    api_successes = 0
    failed_chapter_links = []

    # Start from the checkpoint chapter index
    for i in range(start_chapter_index, len(chapter_links)):
        link = chapter_links[i]
        # Calculate chapter number (starting from 1)
        chapter_num = 1 + i
        print(
            f"\nProcessing chapter {chapter_num} ({i+1}/{len(chapter_links)}): {link}"
        )

        # Try extraction
        chapter_text, extraction_method = extract_chapter_text(link, chapter_num)

        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"\n\n{'='*50}\nCHAPTER {chapter_num}\n{'='*50}\n\n")
            if chapter_text.strip():
                f.write(chapter_text)
                successful_extractions += 1
                if extraction_method == "Local API":
                    api_successes += 1
            else:
                f.write(
                    f"[ERROR: Could not extract content from {link} using Local API]"
                )
                failed_extractions += 1
                failed_chapter_links.append(link)

        if chapter_text.strip():
            print(
                f"✓ Chapter {chapter_num} extracted successfully using {extraction_method}"
            )
        else:
            print(f"✗ Chapter {chapter_num} - extraction failed")

        # Save checkpoint after each chapter
        if all_stats is not None and total_start_time is not None:
            save_checkpoint(story_index, i + 1, all_stats, total_start_time)

        # Wait between chapters (only if not the last chapter)
        if i < len(chapter_links) - 1:
            time.sleep(1)  # Be nice to the servers

    # Return statistics for this story
    return {
        "series_name": series_name,
        "output_file": output_file,
        "total_chapters": len(chapter_links),
        "successful_extractions": successful_extractions,
        "failed_extractions": failed_extractions,
        "failed_chapter_links": failed_chapter_links,
        "api_successes": api_successes,
        "selenium_successes": 0,
        "success_rate": (
            (successful_extractions / len(chapter_links) * 100)
            if len(chapter_links) > 0
            else 0
        ),
        "local_api_efficiency": (
            (api_successes / successful_extractions * 100)
            if successful_extractions > 0
            else 0
        ),
    }


def main():
    file_id = get_file_id_from_script_name(__file__)
    print(f"🚀 Starting Multi-Story Extraction - File {file_id}")
    print(f"📚 Total stories to process: {len(STORIES)}")
    print(f"🔧 Primary method: Local Content Extractor API (fast & reliable)")
    print(f"🔧 Fallback method: None")
    print(f"🔧 Local API URL: {LOCAL_API_URL}")
    print(f"📁 Checkpoint file: checkpoints/extraction_checkpoint_{file_id}.json")
    print("=" * 80)

    # Load checkpoint if exists
    checkpoint = load_checkpoint()
    if checkpoint:
        start_story_index = checkpoint["story_index"]
        start_chapter_index = checkpoint["chapter_index"]
        all_stats = checkpoint["all_stats"]
        total_start_time = checkpoint["total_start_time"]

        print(f"🔄 Resuming from story {start_story_index + 1}/{len(STORIES)}")
        if start_chapter_index > 0:
            print(
                f"🔄 Resuming from chapter {start_chapter_index + 1} within current story"
            )
        print(f"⏭️  Already completed {len(all_stats)} stories")
        print("=" * 80)
    else:
        start_story_index = 0
        start_chapter_index = 0
        all_stats = []
        total_start_time = time.time()
        print(f"🆕 Starting fresh extraction")
        print("=" * 80)

    # Process each story starting from checkpoint
    for story_index in range(start_story_index, len(STORIES)):
        story = STORIES[story_index]
        series_name = story["series_name"]
        chapter_links = story["chapter_links"]

        # If we're resuming the same story, use the chapter index, otherwise start from 0
        current_chapter_index = (
            start_chapter_index if story_index == start_story_index else 0
        )

        story_start_time = time.time()

        try:
            print(
                f"\n📚 Processing story {story_index + 1}/{len(STORIES)}: {series_name}"
            )

            # Process the story (no Selenium)
            stats = process_single_story(
                chapter_links,
                series_name,
                start_chapter_index=current_chapter_index,
                all_stats=all_stats,
                total_start_time=total_start_time,
                story_index=story_index,
            )

            story_end_time = time.time()
            stats["processing_time"] = story_end_time - story_start_time

            # If we're resuming a story, update the existing stats, otherwise append new stats
            if story_index == start_story_index and start_chapter_index > 0:
                # Update existing stats for resumed story
                if len(all_stats) > story_index:
                    # Merge/update the stats for the current story
                    old_stats = all_stats[story_index]
                    stats["successful_extractions"] += old_stats.get(
                        "successful_extractions", 0
                    )
                    stats["failed_extractions"] += old_stats.get(
                        "failed_extractions", 0
                    )
                    stats["api_successes"] += old_stats.get("api_successes", 0)
                    stats["failed_chapter_links"].extend(
                        old_stats.get("failed_chapter_links", [])
                    )
                    stats["processing_time"] += old_stats.get("processing_time", 0)
                    all_stats[story_index] = stats
                else:
                    all_stats.append(stats)
            else:
                all_stats.append(stats)

            print(f"\n✅ Completed {series_name}")
            print(f"⏱️  Processing time: {stats['processing_time']:.1f}s")
            print(f"📊 Success rate: {stats['success_rate']:.1f}%")
            if stats["failed_chapter_links"]:
                failed_links_quoted = [
                    f'"{link}"' for link in stats["failed_chapter_links"]
                ]
                print(f"   ✗ Failed chapters: {', '.join(failed_links_quoted)}")

            # Save checkpoint after each completed story (start at chapter 0 for next story)
            save_checkpoint(story_index + 1, 0, all_stats, total_start_time)

            # Reset chapter index for subsequent stories
            start_chapter_index = 0

        except KeyboardInterrupt:
            print(f"\n⚠️  Extraction interrupted by user")
            print(f"💾 Progress saved. Resume by running the script again.")
            print(f"📍 Will resume from story {story_index + 1}: {series_name}")
            return
        except Exception as e:
            print(f"\n❌ Error processing {series_name}: {str(e)}")
            # Save checkpoint even on error to skip problematic story
            save_checkpoint(story_index + 1, 0, all_stats, total_start_time)
            continue

    total_end_time = time.time()
    total_processing_time = total_end_time - total_start_time

    # Clear checkpoint after successful completion
    clear_checkpoint()

    # Print final summary
    print("\n" + "=" * 80)
    print("📋 FINAL SUMMARY")
    print("=" * 80)

    total_chapters_processed = sum([s["total_chapters"] for s in all_stats])
    total_successful = sum([s["successful_extractions"] for s in all_stats])
    total_failed = sum([s["failed_extractions"] for s in all_stats])
    total_api_successes = sum([s["api_successes"] for s in all_stats])
    total_selenium_successes = 0

    for stats in all_stats:
        print(f"📚 {stats['series_name']}:")
        print(f"   📁 Output: {stats['output_file']}")
        print(
            f"   📊 {stats['successful_extractions']}/{stats['total_chapters']} chapters ({stats['success_rate']:.1f}%)"
        )
        if stats["failed_chapter_links"]:
            failed_links_quoted = [
                f'"{link}"' for link in stats["failed_chapter_links"]
            ]
            print(f"   ❌ Failed chapters: {', '.join(failed_links_quoted)}")
        print(f"   🚀 Local API: {stats['api_successes']}, 🌐 Selenium: 0")
        print(f"   ⏱️  Time: {stats['processing_time']:.1f}s")
        print()

    print(f"🎯 Overall Statistics:")
    print(f"   📖 Total chapters processed: {total_chapters_processed}")
    print(f"   ✅ Successful extractions: {total_successful}")
    print(f"   ❌ Failed extractions: {total_failed}")
    print(
        f"   📈 Overall success rate: {(total_successful/total_chapters_processed*100):.1f}%"
        if total_chapters_processed > 0
        else "Overall success rate: 0%"
    )
    print(f"   🚀 Local API successes: {total_api_successes}")
    print(f"   🌐 Selenium successes: 0")
    print(
        f"   ⚡ Local API efficiency: {(total_api_successes/total_successful*100):.1f}%"
        if total_successful > 0
        else "Local API efficiency: 0%"
    )
    print(f"   ⏱️  Total processing time: {total_processing_time:.1f}s")

    print(f"\n🎉 All stories completed successfully!")


if __name__ == "__main__":
    main()
