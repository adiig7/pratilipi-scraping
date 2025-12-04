import requests
import time
import json

STORIES = [
{
  "series_name": "Requiem of a Broken Heart",
  "chapter_links": [
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-2/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-3/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-4/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-5/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-6/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-7/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-8/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-9/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-10/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-11/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-12/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-13/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-14/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-15/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-16/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-17/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-18/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-19/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-20/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-21/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-22/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-23/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-24/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-25/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-26/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-27/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-28/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-29/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-30/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-31/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-32/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-33/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-34/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-35/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-36/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-37/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-38/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-39/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-40/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-41/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-42/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-43/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-44/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-45/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-46/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-47/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-48/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-49/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-50/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-51/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-52/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-53/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-54/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-55/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-56/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-57/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-58/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-59/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-60/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-61/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-62/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-63/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-64/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-65/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-66/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-67/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-68/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-69/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-70/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-71/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-72/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-73/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-74/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-75/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-76/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-77/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-78/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-79/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-80/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-81/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-82/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-83/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-84/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-85/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-86/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-87/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-88/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-89/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-90/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-91/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-92/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-93/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-94/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-95/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-96/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-97/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-98/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-99/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-100/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-101/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-102/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-103/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-104/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-105/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-106/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-107/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-108/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-109/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-110/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-111/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-112/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-113/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-114/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-115/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-116/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-117/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-118/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-119/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-120/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-121/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-122/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-123/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-124/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-125/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-126/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-127/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-128/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-129/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-130/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-131/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-132/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-133/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-134/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-135/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-136/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-137/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-138/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-139/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-140/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-141/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-142/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-143/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-144/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-145/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-146/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-147/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-148/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-149/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-150/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-151/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-152/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-153/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-154/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-155/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-156/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-157/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-158/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-159/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-160/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-161/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-162/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-163/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-164/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-165/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-166/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-167/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-168/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-169/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-170/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-171/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-172/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-173/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-174/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-175/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-176/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-177/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-178/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-179/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-180/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-181/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-182/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-183/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-184/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-185/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-186/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-187/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-188/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-189/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-190/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-191/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-192/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-193/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-194/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-195/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-196/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-197/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-198/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-199/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-200/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-201/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-202/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-203/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-204/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-205/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-206/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-207/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-208/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-209/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-210/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-211/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-212/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-213/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-214/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-215/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-216/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-217/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-218/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-219/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-220/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-221/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-222/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-223/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-224/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-225/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-226/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-227/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-228/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-229/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-230/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-231/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-232/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-233/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-234/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-235/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-236/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-237/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-238/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-239/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-240/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-241/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-242/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-243/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-244/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-245/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-246/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-247/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-248/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-249/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-250/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-251/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-252/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-253/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-254/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-255/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-256/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-257/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-258/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-259/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-260/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-261/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-262/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-263/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-264/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-265/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-266/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-267/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-268/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-269/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-270/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-271/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-272/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-273/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-274/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-275/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-276/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-277/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-278/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-279/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-280/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-281/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-282/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-283/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-284/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-285/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-286/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-287/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-288/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-289/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-290/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-291/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-292/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-293/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-294/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-295/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-296/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-297/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-298/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-299/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-300/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-301/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-302/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-303/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-304/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-305/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-306/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-307/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-308_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-309/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-310/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-311_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-312_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-313_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-314_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-315_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-316_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-317_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-318_1/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-319/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-320/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-321/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-322/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-323/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-324/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-325/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-326/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-327/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-328/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-329/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-330/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-331/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-332/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-333/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-334/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-335/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-336/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-337/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-338/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-339/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-340/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-341/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-342/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-343/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-344/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-345/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-346/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-347/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-348/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-349/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-350/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-351/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-352/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-353/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-354/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-355/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-356/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-357/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-358/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-359/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-360/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-361/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-362/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-363/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-364/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-365/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-366/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-367/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-368/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-369/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-370/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-371/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-372/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-373/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-374/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-375/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-376/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-377/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-378/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-379/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-380/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-381/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-382/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-383/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-384/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-385/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-386/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-387/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-388/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-389/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-390/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-391/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-392/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-393/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-394/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-395/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-396/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-397/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-398/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-399/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-400/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-401/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-402/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-403/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-404/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-405/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-406/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-407/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-408/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-409/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-410/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-411/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-412/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-413/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-414/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-415/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-416/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-417/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-418/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-419/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-420/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-421/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-422/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-423/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-424/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-425/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-426/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-427/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-428/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-429/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-430/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-431/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-432/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-433/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-434/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-435/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-436/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-437/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-438/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-439/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-440/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-441/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-442/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-443/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-444/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-445/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-446/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-447/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-448/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-449/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-450/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-451/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-452/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-453/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-454/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-455/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-456/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-457/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-458/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-459/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-460/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-461/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-462/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-463/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-464/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-465/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-466/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-467/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-468/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-469/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-470/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-471/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-472/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-473/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-474/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-475/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-476/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-477/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-478/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-479/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-480/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-481/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-482/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-483/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-484/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-485/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-486/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-487/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-488/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-489/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-490/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-491/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-492/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-493/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-494/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-495/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-496/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-497/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-498/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-499/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-500/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-501/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-502/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-503/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-504/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-505/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-506/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-507/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-508/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-509/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-510/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-511/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-512/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-513/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-514/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-515/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-516/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-517/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-518/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-519/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-520/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-521/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-522/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-523/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-524/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-525/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-526/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-527/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-528/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-529/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-530/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-531/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-532/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-533/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-534/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-535/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-536/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-537/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-538/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-539/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-540/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-541/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-542/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-543/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-544/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-545/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-546/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-547/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-548/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-549/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-550/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-551/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-552/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-553/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-554/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-555/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-556/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-557/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-558/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-559/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-560/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-561/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-562/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-563/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-564/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-565/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-566/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-567/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-568/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-569/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-570/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-571/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-572/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-573/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-574/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-575/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-576/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-577/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-578/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-579/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-580/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-581/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-582/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-583/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-584/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-585/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-586/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-587/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-588/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-589/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-590/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-591/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-592/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-593/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-594/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-595/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-596/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-597/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-598/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-599/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-600/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-601/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-602/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-603/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-604/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-605/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-606/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-607/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-608/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-609/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-610/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-611/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-612/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-613/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-614/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-615/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-616/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-617/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-618/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-619/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-620/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-621/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-622/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-623/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-624/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-625/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-626/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-627/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-628/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-629/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-630/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-631/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-632/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-633/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-634/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-635/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-636/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-637/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-638/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-639/",
    "https://galnovels.com/novel/requiem-of-a-broken-heart/chapter-640/"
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