import requests
import time
import json

STORIES = [
{
  "series_name": "Marrying a Secret Zillionaire",
  "chapter_links": [
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-1/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-2/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-3/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-4/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-5/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-6/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-7/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-8/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-9/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-10/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-11/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-12/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-13/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-14/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-15/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-16/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-17/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-18/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-19/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-20/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-21/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-22/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-23/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-24/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-25/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-26/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-27/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-28/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-29/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-30/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-31/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-32/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-33/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-34/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-35/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-36/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-37/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-38/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-39/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-40/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-41/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-42/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-43/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-44/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-45/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-46/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-47/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-48/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-49/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-50/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-51/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-52/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-53/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-54/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-55/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-56/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-57/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-58/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-59/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-60/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-61/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-62/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-63/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-64/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-65/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-66/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-67/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-68/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-69/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-70/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-71/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-72/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-73/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-74/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-75/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-76/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-77/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-78/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-79/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-80/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-81/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-82/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-83/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-84/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-85/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-86/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-87/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-88/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-89/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-90/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-91/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-92/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-93/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-94/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-95/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-96/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-97/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-98/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-99/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-100/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-101/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-102/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-103/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-104/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-105/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-106/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-107/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-108/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-109/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-110/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-111/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-112/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-113/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-114/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-115/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-116/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-117/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-118/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-119/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-120/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-121/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-122/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-123/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-124/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-125/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-126/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-127/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-128/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-129/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-130/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-131/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-132/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-133/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-134/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-135/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-136/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-137/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-138/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-139/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-140/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-141/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-142/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-143/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-144/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-145/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-146/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-147/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-148/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-149/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-150/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-151/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-152/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-153/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-154/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-155/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-156/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-157/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-158/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-159/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-160/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-161/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-162/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-163/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-164/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-165/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-166/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-167/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-168/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-169/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-170/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-171/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-172/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-173/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-174/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-175/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-176/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-177/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-178/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-179/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-180/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-181/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-182/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-183/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-184/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-185/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-186/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-187/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-188/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-189/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-190/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-191/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-192/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-193/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-194/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-195/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-196/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-197/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-198/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-199/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-200/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-201/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-202/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-203/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-204/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-205/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-206/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-207/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-208/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-209/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-210/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-211/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-212/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-213/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-214/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-215/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-216/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-217/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-218/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-219/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-220/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-221/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-222/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-223/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-224/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-225/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-226/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-227/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-228/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-229/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-230/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-231/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-232/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-233/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-234/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-235/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-236/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-237/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-238/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-239/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-240/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-241/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-242/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-243/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-244/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-245/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-246/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-247/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-248/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-249/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-250/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-251/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-252/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-253/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-254/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-255/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-256/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-257/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-258/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-259/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-260/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-261/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-262/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-263/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-264/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-265/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-266/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-267/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-268/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-269/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-270/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-271/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-272/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-273/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-274/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-275/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-276/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-277/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-278/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-279/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-280/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-281/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-282/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-283/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-284/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-285/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-286/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-287/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-288/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-289/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-290/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-291/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-292/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-293/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-294/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-295/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-296/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-297/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-298/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-299/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-300/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-301/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-302/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-303/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-304/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-305/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-306/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-307/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-308/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-309/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-310/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-311/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-312/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-313/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-314/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-315/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-316/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-317/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-318/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-319/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-320/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-321/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-322/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-323/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-324/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-325/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-326/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-327/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-328/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-329/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-330/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-331/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-332/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-333/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-334/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-335/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-336/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-337/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-338/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-339/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-340/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-341/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-342/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-343/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-344/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-345/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-346/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-347/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-348/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-349/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-350/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-351/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-352/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-353/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-354/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-355/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-356/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-357/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-358/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-359/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-360/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-361/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-362/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-363/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-364/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-365/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-366/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-367/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-368/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-369/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-370/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-371/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-372/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-373/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-374/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-375/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-376/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-377/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-378/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-379/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-380/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-381/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-382/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-383/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-384/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-385/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-386/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-387/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-388/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-389/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-390/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-391/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-392/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-393/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-394/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-395/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-396/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-397/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-398/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-399/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-400/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-401/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-402/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-403/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-404/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-405/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-406/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-407/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-408/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-409/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-410/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-411/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-412/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-413/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-414/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-415/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-416/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-417/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-418/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-419/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-420/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-421/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-422/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-423/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-424/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-425/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-426/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-427/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-428/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-429/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-430/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-431/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-432/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-433/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-434/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-435/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-436/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-437/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-438/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-439/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-440/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-441/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-442/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-443/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-444/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-445/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-446/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-447/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-448/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-449/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-450/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-451/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-452/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-453/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-454/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-455/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-456/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-457/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-458/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-459/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-460/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-461/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-462/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-463/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-464/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-465/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-466/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-467/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-468/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-469/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-470/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-471/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-472/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-473/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-474/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-475/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-476/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-477/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-478/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-479/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-480/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-481/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-482/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-483/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-484/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-485/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-486/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-487/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-488/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-489/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-490/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-491/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-492/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-493/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-494/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-495/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-496/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-497/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-498/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-499/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-500/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-501/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-502/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-503/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-504/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-505/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-506/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-507/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-508/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-509/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-510/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-511/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-512/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-513/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-514/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-515/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-516/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-517/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-518/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-519/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-520/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-521/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-522/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-523/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-524/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-525/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-526/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-527/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-528/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-529/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-530/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-531/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-532/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-533/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-534/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-535/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-536/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-537/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-538/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-539/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-540/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-541/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-542/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-543/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-544/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-545/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-546/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-547/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-548/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-549/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-550/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-551/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-552/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-553/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-554/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-555/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-556/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-557/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-558/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-559/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-560/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-561/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-562/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-563/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-564/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-565/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-566/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-567/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-568/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-569/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-570/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-571/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-572/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-573/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-574/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-575/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-576/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-577/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-578/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-579/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-580/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-581/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-582/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-583/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-584/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-585/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-586/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-587/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-588/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-589/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-590/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-591/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-592/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-593/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-594/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-595/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-596/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-597/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-598/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-599/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-600/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-601/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-602/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-603/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-604/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-605/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-606/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-607/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-608/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-609/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-610/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-611/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-612/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-613/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-614/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-615/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-616/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-617/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-618/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-619/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-620/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-621/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-622/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-623/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-624/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-625/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-626/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-627/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-628/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-629/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-630/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-631/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-632/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-633/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-634/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-635/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-636/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-637/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-638/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-639/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-640/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-641/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-642/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-643/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-644/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-645/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-646/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-647/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-648/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-649/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-650/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-651/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-652/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-653/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-654/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-655/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-656/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-657/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-658/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-659/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-660/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-661/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-662/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-663/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-664/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-665/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-666/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-667/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-668/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-669/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-670/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-671/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-672/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-673/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-674/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-675/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-676/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-677/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-678/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-679/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-680/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-681/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-682/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-683/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-684/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-685/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-686/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-687/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-688/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-689/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-690/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-691/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-692/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-693/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-694/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-695/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-696/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-697/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-698/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-699/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-700/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-701/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-702/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-703/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-704/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-705/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-706/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-707/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-708/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-709/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-710/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-711/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-712/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-713/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-714/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-715/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-716/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-717/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-718/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-719/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-720/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-721/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-722/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-723/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-724/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-725/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-726/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-727/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-728/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-729/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-730/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-731/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-732/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-733/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-734/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-735/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-736/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-737/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-738/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-739/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-740/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-741/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-742/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-743/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-744/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-745/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-746/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-747/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-748/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-749/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-750/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-751/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-752/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-753/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-754/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-755/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-756/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-757/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-758/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-759/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-760/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-761/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-762/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-763/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-764/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-765/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-766/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-767/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-768/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-769/",
    "https://galnovels.com/novel/marrying-a-secret-zillionaire/chapter-770/"
  ]
}
]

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