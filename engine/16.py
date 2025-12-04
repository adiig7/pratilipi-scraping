import requests
import time
import json

STORIES = [
{
  "series_name": "The God of War by Useless Scholar",
  "chapter_links": [
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-2",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-3",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-4",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-5",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-6?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-7",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-8",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-9",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-10",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-11?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-12",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-13?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-14?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-15",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-16",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-17?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-18?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-19",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-20",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-21",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-22",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-23",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-24",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-25",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-26",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-27",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-28",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-29",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-30",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-31?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-32",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-33",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-34?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-35?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-36",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-37?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-38",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-39?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-40",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-41",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-42",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-43",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-44?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-45?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-46",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-47",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-48?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-49",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-50",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-51?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-52",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-53",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-54",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-55",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-56",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-57",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-58",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-59",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-60",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-61",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-62?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-63?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-64?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-65",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-66",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-67",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-68",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-69",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-70",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-71",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-72",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-73",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-74?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-75",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-76?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-77",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-78",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-79",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-80",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-81",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-82",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-83?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-84",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-85",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-86",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-87?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-88",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-89",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-90?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-91",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-92?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-93",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-94?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-95?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-96?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-97?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-98?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-99?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-100",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-101?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-102",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-103",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-104",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-105?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-106?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-107?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-108",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-109",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-110?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-111",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-112",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-113",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-114",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-115",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-116",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-117",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-118",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-119",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-120",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-121",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-122?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-123?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-124",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-125",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-126",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-127?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-128?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-129?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-130?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-131",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-132",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-133",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-134",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-135",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-136",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-137",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-138",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-139",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-140",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-141",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-142?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-143",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-144",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-145?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-146?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-147",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-148?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-149",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-150",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-151",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-152",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-153",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-154",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-155",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-156",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-157",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-158",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-159",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-160",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-161",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-162",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-163",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-164",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-165",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-166",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-167?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-168",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-169",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-170",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-171?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-172",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-173?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-174?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-175",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-176",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-177",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-178",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-179",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-180",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-181",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-182",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-183?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-184",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-185",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-186",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-187",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-188?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-189",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-190",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-191",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-192",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-193",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-194",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-195",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-196",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-197",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-198",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-199",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-200?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-201?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-202",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-203?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-204",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-205",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-206",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-207",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-208",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-209?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-210",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-211",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-212?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-213",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-214",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-215?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-216?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-217?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-218?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-219?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-220",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-221?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-222",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-223",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-224",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-225",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-226?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-227?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-228",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-229?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-230",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-231",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-232",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-233",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-234?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-235?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-236",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-237?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-238",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-239",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-240?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-241",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-242",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-243",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-244",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-245",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-246?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-247?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-248",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-249",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-250?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-251?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-252?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-253",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-254?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-255?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-256",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-257",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-258",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-259?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-260?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-261?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-262?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-263?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-264?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-265?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-266?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-267?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-268?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-269?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-270?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-271",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-272?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-273?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-274?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-275",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-276",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-277",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-278",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-279",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-280",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-281",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-282",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-283",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-284?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-285",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-286?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-287?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-288",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-289",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-290?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-291?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-292",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-293?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-294",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-295?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-296",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-297",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-298",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-299",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-300?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-301",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-302",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-303?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-304?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-305?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-306?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-307?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-308?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-309?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-310",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-311?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-312",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-313?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-314",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-315?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-316?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-317",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-318",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-319?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-320?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-321",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-322",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-323",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-324?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-325?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-326",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-327?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-328",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-329?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-330",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-331?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-332?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-333",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-334?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-335",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-336",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-337",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-338",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-339",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-340?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-341?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-342?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-343?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-344?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-345?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-346?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-347?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-348?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-349?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-350",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-351?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-352",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-353",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-354?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-355?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-356?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-357",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-358",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-359",
    "https://noveldrama.org/noveldrama/the-god-of-war-by-useless-scholar/chapter-360?subsite&#x3D;1"
  ]
}]




# Thruuu API Configuration
THRUUU_API_URL = "https://thruuu-free-tools-server.herokuapp.com/extract-body-content"
THRUUU_HEADERS = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-US,en;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'DNT': '1',
    'Origin': 'https://thruuu.com',
    'Pragma': 'no-cache',
    'Referer': 'https://thruuu.com/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Linux; Android 8.0.0; SM-G955U Build/R16NW) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Mobile Safari/537.36',
    'sec-ch-ua': '"Chromium";v="136", "Google Chrome";v="136", "Not.A/Brand";v="99"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"'
}

def extract_chapter_text_api(chapter_url, timeout=30, max_retries=20):
    """Extract text using Thruuu API directly with requests and retry logic"""
    for attempt in range(max_retries):
        try:
            payload = {"url": chapter_url}
            
            response = requests.post(
                THRUUU_API_URL,
                headers=THRUUU_HEADERS,
                json=payload,
                timeout=timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data.get('content', '')
                if content and content.strip():
                    if attempt > 0:
                        print(f"    ✓ API succeeded on attempt {attempt + 1}")
                    return content.strip()
                else:
                    print(f"    API returned empty content for {chapter_url}")
                    if attempt < max_retries - 1:
                        print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                        time.sleep(2)  # Wait 2 seconds before retry
                        continue
                    return ""
            else:
                print(f"    API request failed with status {response.status_code}: {response.text[:100]}")
                if attempt < max_retries - 1:
                    print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                    time.sleep(2)  # Wait 2 seconds before retry
                    continue
                return ""
                
        except requests.exceptions.Timeout:
            print(f"    API request timed out for {chapter_url}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except requests.exceptions.RequestException as e:
            print(f"    API request error for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except json.JSONDecodeError as e:
            print(f"    Failed to parse API response for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
        except Exception as e:
            print(f"    Unexpected error in API extraction for {chapter_url}: {str(e)}")
            if attempt < max_retries - 1:
                print(f"    Retrying... (attempt {attempt + 2}/{max_retries})")
                time.sleep(2)  # Wait 2 seconds before retry
                continue
            return ""
    
    print(f"    All {max_retries} API attempts failed for {chapter_url}")
    return ""

def extract_chapter_text(chapter_url, chapter_num):
    """Extract text from a chapter using API only (no fallback)"""
    print(f"  Trying Thruuu API for chapter {chapter_num}")
    
    # Try API extraction only
    api_text = extract_chapter_text_api(chapter_url)
    if api_text.strip():
        print(f"  ✓ Thruuu API succeeded")
        return api_text, "API"
    
    print(f"  ✗ Extraction failed (API only, no fallback)")
    return "", "Failed"

def process_single_story(chapter_links, series_name):
    """Process a single story and return statistics (no Selenium)"""
    print(f"\n{'='*80}")
    print(f"📚 Starting extraction for: {series_name}")
    print(f"📖 Total chapters: {len(chapter_links)}")
    print(f"{'='*80}")
    
    print(f"Processing {len(chapter_links)} chapter links")
    
    # Create output filename based on series name
    output_file = f"{series_name.lower().replace(' ', '_').replace('-', '_')}_chapters.txt"
    
    # Create the file if it doesn't exist or clear it if it does
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"# {series_name} - Extracted Chapters\n\n")
    
    successful_extractions = 0
    failed_extractions = 0
    api_successes = 0
    failed_chapter_links = []
    
    for i, link in enumerate(chapter_links):
        # Calculate chapter number (starting from 1)
        chapter_num = 1 + i
        print(f"\nProcessing chapter {chapter_num} ({i+1}/{len(chapter_links)}): {link}")
        
        # Try extraction
        chapter_text, extraction_method = extract_chapter_text(link, chapter_num)
        
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"\n\n{'='*50}\nCHAPTER {chapter_num}\n{'='*50}\n\n")
            if chapter_text.strip():
                f.write(chapter_text)
                successful_extractions += 1
                if extraction_method == "API":
                    api_successes += 1
            else:
                f.write(f"[ERROR: Could not extract content from {link} using API]")
                failed_extractions += 1
                failed_chapter_links.append(link)
        
        if chapter_text.strip():
            print(f"✓ Chapter {chapter_num} extracted successfully using {extraction_method}")
        else:
            print(f"✗ Chapter {chapter_num} - extraction failed")
        
        # Wait between chapters (only if not the last chapter)
        if i < len(chapter_links) - 1:
            time.sleep(1)  # Be nice to the servers
    
    # Return statistics for this story
    return {
        'series_name': series_name,
        'output_file': output_file,
        'total_chapters': len(chapter_links),
        'successful_extractions': successful_extractions,
        'failed_extractions': failed_extractions,
        'failed_chapter_links': failed_chapter_links,
        'api_successes': api_successes,
        'selenium_successes': 0,
        'success_rate': (successful_extractions/len(chapter_links)*100) if len(chapter_links) > 0 else 0,
        'api_efficiency': (api_successes/successful_extractions*100) if successful_extractions > 0 else 0
    }

def main():
    print(f"🚀 Starting Multi-Story Extraction")
    print(f"📚 Total stories to process: {len(STORIES)}")
    print(f"🔧 Primary method: Thruuu API (fast)")
    print(f"🔧 Fallback method: None (Selenium removed)")
    print("=" * 80)
    
    # No Selenium driver initialization
    
    # Process each story
    all_stats = []
    total_start_time = time.time()
    
    for story_index, story in enumerate(STORIES):
        series_name = story["series_name"]
        chapter_links = story["chapter_links"]
        
        story_start_time = time.time()
        
        try:
            # Process the story (no Selenium)
            stats = process_single_story(chapter_links, series_name)
            
            story_end_time = time.time()
            stats['processing_time'] = story_end_time - story_start_time
            all_stats.append(stats)
            
            print(f"\n✅ Completed {series_name}")
            print(f"⏱️  Processing time: {stats['processing_time']:.1f}s")
            print(f"📊 Success rate: {stats['success_rate']:.1f}%")
            if stats['failed_chapter_links']:
                failed_links_quoted = [f'"{link}"' for link in stats['failed_chapter_links']]
                print(f"   ✗ Failed chapters: {', '.join(failed_links_quoted)}")
            
        except Exception as e:
            print(f"\n❌ Error processing {series_name}: {str(e)}")
            continue
    
    total_end_time = time.time()
    total_processing_time = total_end_time - total_start_time
    
    # Print final summary
    print("\n" + "="*80)
    print("📋 FINAL SUMMARY")
    print("="*80)
    
    total_chapters_processed = sum([s['total_chapters'] for s in all_stats])
    total_successful = sum([s['successful_extractions'] for s in all_stats])
    total_failed = sum([s['failed_extractions'] for s in all_stats])
    total_api_successes = sum([s['api_successes'] for s in all_stats])
    total_selenium_successes = 0
    
    for stats in all_stats:
        print(f"📚 {stats['series_name']}:")
        print(f"   📁 Output: {stats['output_file']}")
        print(f"   📊 {stats['successful_extractions']}/{stats['total_chapters']} chapters ({stats['success_rate']:.1f}%)")
        if stats['failed_chapter_links']:
            failed_links_quoted = [f'"{link}"' for link in stats['failed_chapter_links']]
            print(f"   ❌ Failed chapters: {', '.join(failed_links_quoted)}")
        print(f"   🚀 API: {stats['api_successes']}, 🌐 Selenium: 0")
        print(f"   ⏱️  Time: {stats['processing_time']:.1f}s")
        print()
    
    print(f"🎯 Overall Statistics:")
    print(f"   📖 Total chapters processed: {total_chapters_processed}")
    print(f"   ✅ Successful extractions: {total_successful}")
    print(f"   ❌ Failed extractions: {total_failed}")
    print(f"   📈 Overall success rate: {(total_successful/total_chapters_processed*100):.1f}%")
    print(f"   🚀 API successes: {total_api_successes}")
    print(f"   🌐 Selenium successes: 0")
    print(f"   ⚡ API efficiency: {(total_api_successes/total_successful*100):.1f}%" if total_successful > 0 else "API efficiency: 0%")
    print(f"   ⏱️  Total processing time: {total_processing_time:.1f}s")

if __name__ == "__main__":
    main()