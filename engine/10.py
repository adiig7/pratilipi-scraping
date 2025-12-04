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
  "series_name": "Supreme Mars",
  "chapter_links": [
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1-hollowburg",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-2-hapless-bastard",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-3-the-lawsons",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-4-traitor",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-5-daughter?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-6-dont-you-have-a-heart?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-7-youre-digging-your-own-grave?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-8-dad",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-9-please-dont-go",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-10-a-freak-show",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-11-youre-not-helping?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-12-the-bet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-13-a-dirty-trick",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-14-the-story-of-angel",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-15-go-home",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-16-the-result",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-17-an-eye-for-an-eye?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-18-shocking-news",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-19-the-wedding?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-20-warships",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-21-rejection",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-22-mermaid",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-23-bottoms-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-24-shot-dead",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-25-do-you-know-what-day-it-is",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-26-get-lost?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-27-go-back-to-where-you-came-from",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-28-sharon",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-29-a-gift-for-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-30-dad-will-take-you-home?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-31-impulsive?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-32-wallace-spencer?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-33-founding-father",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-34-martial-maestro?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-35-used-to-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-36-blacklist",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-37-defaulting",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-38-wreck-this-place",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-39-tremendous-shock?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-40-betrayal?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-41-an-eye-for-an-eye?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-42-its-about-ability?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-43-one-cannot-be-too-greedy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-44-public-infamy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-45-cut-off-all-ties?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-46-an-angel",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-47-blacklisted?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-48-doom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-49-the-perry-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-50-asking-for-forgiveness",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-51-serve-the-drink?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-52-a-dog-eat-dog-world",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-53-kingston-chamber-of-commerce?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-54-divorce",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-55-im-in-trouble",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-56-life-and-death?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-57-a-medical-disturbance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-58-needle-punishment",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-59-why-did-you-have-to-raise-new-issues",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-60-extortion?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-61-a-lose-lose-situation?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-62-nadine-moore",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-63-justice-over-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-64-cedric-reyes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-65-retribution",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-66-new-sleeping-arrangements",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-67-daddys-story",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-68-the-legal-representative",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-69-on-their-knees",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-70-vesper-corporations-gift",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-71-the-ford-family-changed-sides?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-72-enemies-on-a-narrow-road?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-73-extreme-joy-begets-sorrow",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-74-in-wine-there-is-truth?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-75-head-of-the-kingston-chamber-of-commerce?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-76-to-see-god?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-77-ruthless-ambition",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-78-courting-death",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-79-mercy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-80-the-cat-and-mouse-game",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-81-give-them-a-chance?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-82-its-hard-to-change-ones-nature?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-83-mr-lawson-came?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-84-ejection?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-85-cant-get-a-penny?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-86-be-aware-of-villains?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-87-ill-go-back-to-my-home",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-88-the-law-enforcement-in-plain-clothes?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-89-turn-paper-into-knife",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-90-it-was-too-late",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-91-powerful-enemies?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-92-the-ford-family-in-chan-city?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-93-terrible-revenge?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-94-making-things-worse?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-95-the-destruction-of-the-ford-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-96-good-for-nothing",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-97-in-the-same-boat",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-98-bite-the-hand-that-feeds?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-99-the-ford-family-submits",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-100-the-honor",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-101-loot-a-burning-house?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-102-time-is-money",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-103-one-hundred-thousand-yuan?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-104-captain-obvious",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-105-the-richest-man-is-here?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-106-buttering-up-leo",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-107-way-out-of-your-league",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-108-you-shouldnt-pay-for-this",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-109-use-your-hand",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-110-girl-crush",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-111-i-got-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-112-an-old-friend-of-yours",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-113-take-good-care-of-him?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-114-supreme-member",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-115-do-you-still-remember-me",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-116-would-you-do-me-the-honor",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-117-a-beautiful-dance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-118-get-out-of-here?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-119-right-in-front-of-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-120-the-lawsons-blood-doesnt-run-through-my-veins",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-121-the-villain-brought-suit-against-his-victims",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-122-the-construction-project?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-123-real-and-fake-owner",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-124-three-sins",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-125-the-wifes-betrayal?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-126-hostile-takeover?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-127-one-step-back-today-for-two-steps-forward-tomorrow?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-128-i-want-to-turn-myself-in?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-129-disclosure-of-the-truth?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-130-get-the-vesper-corporation-back",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-131-the-final-boast",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-132-boss-was-here?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-133-a-mad",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-134-no-truth-could-be-concealed-forever?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-135-a-shameless-traitor?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-136-three-crucial-announcements?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-137-exposure-of-the-secret?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-138-loyal-families-in-country-yd",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-139-father-and-son",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-140-collusion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-141-kidnapping",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-142-you-are-not-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-143-the-wrong-person",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-144-the-third-party",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-145-death-is-my-mercy-for-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-146-going-against-the-prevailing-trend?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-147-candid-photography?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-148-disfigurement",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-149-giving-up-the-oppotunity",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-150-a-big-gift?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-151-bite-off-more-than-one-can-chew",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-152-kate",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-153-expelled-from-the-lawson-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-154-after-tonight-the-lawson-family-will-disappear",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-155-the-mystery-case-five-years-ago",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-156-proposal-from-the-hudson-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-157-penny-wise-and-pound-foolish?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-158-disciples-of-music-maestro?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-159-a-bird-startled-by-a-bow",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-160-emilia-as-target?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-161-the-simpson-familys-revenge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-162-two-choices",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-163-treating-leo-in-the-same-way-as-miss-lawson?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-164-we-will-obey-every-word-mr-cohen-commands",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-165-hot-girl-in-sports-car",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-166-carolines-change-of-mind",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-167-the-henderson-familys-provocation",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-168-the-arrival-of-the-spencer-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-169-daughter-of-the-perry-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-170-killing-him-if-you-want?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-171-a-wasp-woman",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-172-the-resolution-of-the-nicholsons?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-173-a-warning-to-the-others",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-174-the-sentiment-that-hid-inside",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-175-a-love-of-immorality",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-176-the-couples-night",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-177-the-first-date",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-178-man-shouldnt-beat-woman",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-179-the-crush-of-knowledge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-180-steward-family-s-ambition",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-181-plunder-and-ravage",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-182-despicable-means",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-183-snatch-food-from-a-tiger",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-184-womens-scheming",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-185-like-the-god-of-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-186-codename-bat",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-187-the-mystery-of-phantom?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-188-serial-killing-game",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-189-emilia-was-lost",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-190-the-wrath-of-commander-of-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-191-a-million-soldiers?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-192-bat-man",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-193-darkness?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-194-uninvited-guest",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-195-meeting-sharon",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-196-who-is-the-murderer",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-197-that-sir?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-198-theres-something-wrong",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-199-change-him",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-200-go-to-hell",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-201-retaliation?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-202-the-most-beloved-one",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-203-wedding",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-204-turquoise",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-205-be-nice-to-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-206-going-crazy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-207-confess",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-208-poisoned",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-209-show-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-210-call-for-help",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-211-a-rose-with-thorns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-212-a-natural-or-illegitimate-son",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-213-the-past-of-the-perrys?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-214-the-video-was-released?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-215-things-were-getting-worse",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-216-cooperative-partner",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-217-the-exclusive-news?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-218-fight-fire-with-fire",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-219-you-reap-what-you-sow",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-220-the-deadly-knife",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-221-will-kill",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-222-mentoring-relationship",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-223-internal-turmoil?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-224-the-one-behind",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-225-they-were-kicked-out",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-226-the-master-of-international-commerce-center?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-227-the-property?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-228-the-end-of-good-days",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-229-heaven-and-hell",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-230-human-comedy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-231-ewan-hudson",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-232-punishment",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-233-leos-promise?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-234-jaxon-hamilton",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-235-madam-of-the-hudson-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-236-on-the-eve-of-wedding",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-237-marriage-by-capture",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-238-i-dont-care?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-239-marriage-announcement-in-public",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-240-the-collapse-of-the-hudson-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-241-smashed-to-pieces?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-242-life-for-life",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-243-caroline-acknowledged-her-new-mother?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-244-fatal-racing-car?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-245-hatching-a-plot?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-249-merciless?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-250-arrogant-as-wilson-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-252-unauthorized?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-253-the-fierce-little-girl",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-254-humans-are-born-evil",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-255-playing-hard-to-get?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-256-bow-down-and-surrender?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-257-killing-intent-exposed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-258-ever-heard-of-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-259-underbred",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-260-the-queen-of-killers",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-261-spank-that-kid",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-262-hunter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-263-3000-killers?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-264-goddess-of-the-night",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-265-the-end-of-story?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-266-lydias-family-background?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-267-give-you-happiness?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-268-life-planning?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-269-not-a-kind-banquet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-270-old-enemies-getting-back",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-271-catch-you-all?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-272-all-the-powerful-forces-arrived",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-273-to-start-a-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-274-its-your-turn-now",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-275-a-big-favor?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-276-see-her-parents-in-law?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-277-indifferent-mother-in-law?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-278-family-status",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-279-forced-them-to-divorce?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-280-the-ford-familys-secret?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-281-ill-intended-praise",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-282-obedience?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-283-hurry-up?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-284-martial-maestro",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-285-president?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-286-chairman-of-the-board?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-287-a-turtledove-takes-over-the-net-of-a-magpie?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-288-the-story-of-the-richest-man?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-289-lydias-aunt",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-290-dangerous-aunt",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-291-kid-time-to-grow-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-292-whats-in-his-mind",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-293-the-final-moment?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-294-turn-the-table?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-295-time-to-revenge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-296-a-chance-to-live",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-297-to-kill-william",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-298-thetwo-vice-presidents",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-299-rebellion-in-the-l-group",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-300-the-sunny-entertainment?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-301-am-i-deserve-now?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-302-came-alone",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-303-you-cant-have-your-cake-and-eat-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-304-shes-my-comrades-wife",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-305-family-reunion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-306-farewell?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-307-kidnap",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-308-leos-wrath",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-309-the-henderson-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-310-remarry",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-311-her-loyalty",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-312-a-coffin",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-313-threat",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-314-reburn",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-315-reunion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-316-hidding-in-the-coffin",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-317-leos-weaknesses",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-318-the-strong-father-in-law",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-319-the-father-in-law-and-the-son-in-law?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-320-an-unqualified-dad",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-321-second-wife",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-322-scheming",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-323-i-cant-remember-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-324-are-you-doing-charity",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-325-the-game-is-on",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-326-self-do-self-have",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-327-the-fragrance-of-pollen?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-328-ruthless-leo?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-329-the-emperors-new-clothes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-330-luna-reappeared",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-331-you-still-havent-learned-your-lesson",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-332-the-face-out-of-the-window",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-333-are-you-crazy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-334-why-didnt-you-tell-me-you-were-from-phantom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-335-now-kiss-me",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-336-the-day-is-still-young",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-337-caroline-is-beaten?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-338-i-disagree",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-339-i-am-the-leader",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-340-no-hope",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-341-a-chance-to-prove",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-342-bad-news",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-343-survive",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-344-raid?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-345-lunas-coming",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-346-tear-down-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-347-just-tear-it-down?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-348-law-of-the-jungle",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-349-the-singing-of-cicada",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-350-three-days-to-pay-back?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-351-all-the-lands-in-the-world-belong-to-the-king?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-352-the-end-day-for-the-watts-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-353-kneel-until-death",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-354-i-dont-hate-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-355-invitation-in-person",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-356-the-fake-boyfriend",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-357-good-deeds",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-358-nobody",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-359-no-ticket",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-360-body-search",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-361-supreme-power",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-362-dont-do-it-again",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-363-the-cohen-family-from-valenham",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-364-he-was-fabulously-wealthy?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-365-vicious-competition?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-366-meet-kate-again?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-367-the-life-saver",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-368-a-presumptuous-request",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-369-the-lady-of-the-palmer-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-370-want-a-younger-brother",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-371-emilias-choice",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-372-a-conference",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-373-head-to-the-hotel?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-374-booze",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-375-a-tough-slap",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-376-the-mysterious-wealthy-young-master",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-377-foxs-tail?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-378-who-has-the-final-say?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-379-overbearing-the-palmer-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-380-kill-the-chicken-to-warn-the-monkey?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-381-the-watts-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-382-welcome-home-young-master",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-383-youre-mistaken",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-384-frank-is-dead",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-385-a-storm-is-brewing?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-386-arent-you-a-slut",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-387-the-will",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-388-the-sly-old-fox?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-389-regret-having-married-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-390-he-took-a-bullet-for-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-391-a-dilemma",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-392-the-same-blood-type",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-393",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-394",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-395",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-396-another-chaos?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-397",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-398?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-399-the-real-mastermind",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-400-not-in-the-mood-for-stupid-games",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-401-you-know-supreme-mar",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-402-medical-saint-of-the-seven-personages-in-country-x",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-403-keep-you-safe-for-life",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-404-the-doctors-benevolence",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-405-sharons-origins",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-406-unreasonable-bitch",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-407-imminent-danger",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-408-bury-the-hatchet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-409-misjudge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-410-mysterious-number",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-411-the-close-relative-he-missed-the-most",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-412",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-413",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-414",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-415",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-416",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-417-greedy-as-a-wolf",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-418-a-shrew?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-419-the-lost-pearl",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-420-presence-of-the-brooks-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-421-swore-to-follow?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-422-the-lawson-family-declared-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-423-l-group-went-bankrupt?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-424-make-an-end?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-425-womens-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-426-he-got-to-pick-one",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-427-your-death-is-near",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-428-all-is-out",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-429-the-hamiltons-doomsday",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-430-the-killer-from-westernland",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-431-dragonlord-in-northernland?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-432-the-hamilton-family-was-eliminated?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-433-i-have-no-regret-being-killed-by-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-434-i-hope-you-will-have-a-good-and-long-life",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-435-a-perfect-escape-plan?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-436-get-caught",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-437-here-comes-judith",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-438-give-away-atlas",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-439-disaster?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-440-desperate?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-441-statue-of-the-commander-of-wyverns",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-442-jp-commerce-association?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-443-a-drink-with-music-maestro",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-444-dont-leave?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-445-the-idiot-of-the-newman-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-446-the-dragonlord-badge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-447-the-northernland-conference?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-448-whom-did-he-come-for",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-449-fake-submission?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-450-a-human-trafficker",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-451-lydias-mother",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-452-buddha-didnt-know-love",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-453-the-phoenix-is-back-to-the-nest",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-454-serving-the-same-man?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-455-im-the-vice-president",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-456-being-mocked?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-457-smash-her-head?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-458-here-comes-alan",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-459-outstanding-talents",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-460-irenes-attempt",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-461-look-down-upon",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-462-all-dismissed?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-463-my-company?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-464-far-from-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-465-your-junior",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-466-the-class-reunion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-467-he-is-just-so-so",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-468-promoted-to-general-manager?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-469-i-have-to-answer-this-call",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-470-the-hidden-boss",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-471-edwin-gill-went-nuts",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-472-he-is-my-friend",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-473-you-are-the-sincerest-one",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-474-we-cant-overstep-the-boundaries",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-475-lydia-burst-into-tears",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-476-paint-on-the-scalp",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-477-mistake?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-478-expelled?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-479-by-the-order-of-mr-parker?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-480-you-shall-never-pass",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-481-you-cant-stop-me?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-482-the-two-princesses?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-483-get-out-of-here",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-484-does-it-fit",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-485-tailor-made",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-486-the-best-gift",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-487-you-cant-afford-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-488-survivors-of-the-hudson-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-489-mend-his-way",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-490-a-blind-date",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-491-the-hudson-familys-inheritance?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-492-you-guys-are-already-out?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-493-take-pictures-of-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-494-it-was-marcel",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-495-kill-them-all",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-496-ive-got-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-497-three-predictions",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-498-the-real-enemy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-499-bleeding-nadine",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-500-turbulence?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-501-none-of-them?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-502-stupid-assembly?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-503-being-aggressive",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-504-a-game",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-505-the-next-round?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-506-knock-him-over",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-507-unqualified?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-508-the-scheme?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-509-the-wild-ambition-of-the-grant-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-510-lydia-was-pregnant",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-511-twisting-the-truth",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-512-we-are-a-team",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-513-emilias-first-battle",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-514-i-dont-take-the-blame?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-515-cole-the-god-of-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-516-born-to-be-the-king",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-517-incredible-story",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-518-the-banquet?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-519-betray",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-520-because-of-love",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-521-grounded-in-the-cellar",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-522-wearing-circle-lenses",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-523-fatal-stare",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-524-the-strongest-of-the-watts-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-525-for-the-future-patriarch?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-526-see-you-die",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-527-death-knell",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-528-the-powerful-were-all-here?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-529-the-three-rich-families?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-530-tense-air?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-531-are-you-scared?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-532-the-twin-killers-fall?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-533-stop-crying",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-534-ill-eat-it",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-535-he-has-to-be-punished",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-536-louiss-arrival",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-537-big-surprise",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-538-pay-the-price",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-539-unexpected-invitation",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-540-a-trap?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-541-karl-came",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-542-dont-you-ever-think-of-marrying-into-our-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-543-you-are-pregnant",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-544-she-must-have-an-abortion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-545-the-dark-dragon-guards",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-546-strong-mother-in-law",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-547-this-road-is-impossible",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-548-guard-all-the-way?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-549-an-old-story",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-550-the-shadow-and-the-sword",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-551-surveying-the-archives?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-552-sino-ocean-group?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-553-spencers",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-554-the-strongest-reign-supreme?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-555-hes-not-qualified?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-556-beaten-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-557-pearl-martial-arts-association",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-558-spencers-orphans",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-559-the-name-of-the-commander-of-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-560-ying-lie-mountain-resort?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-561-honor-full?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-562-the-culture-of-the-drinking?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-563-cant-live-well",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-564-the-wyverns-alternate?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-565-worshiping-the-statue-of-the-commander-of-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-566-shout-out-to-the-instructor",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-567-wont-fight",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-568-the-value-of-being-alive",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-569-nadines-rebellion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-570-commercial-plagiarism",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-571-revealing-the-truth?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-572-patent-title?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-573-the-largest-shareholder?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-574-you-are-unlucky",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-575-doubling-back?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-576-ruthless-dismissal?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-577-commerce-maestro-calls?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-578-the-confidence?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-579-returning-the-whole-thing-to-its-owner?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-580-enemies-meet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-581-above-the-royal-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-582-love-of-nonsense?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-583-he-knows-inner-strength",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-584-euan-newman",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-585-against-the-ethos?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-586-hopkins-alliance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-587-foreign-powers?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-588-my-pearl-people?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-589-the-earth-falls-apart?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-590-calling-out-to-martial-maestro?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-591-east-of-the-city-and-west-of-the-city?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-592-the-man-is-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-593-first-meeting?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-594-invitation-from-martial-maestro",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-595-hello-mrs-cohen",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-596-disciples-of-the-god-of-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-597-facing-up-to-the-conflict?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-598-the-making-of-the-seven-maestros?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-599-he-must-die?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-600-passing-by?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-601-spies",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-602-living-on-the-streets",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-603-workers-friends",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-604-the-presidents-threat",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-605-you-are-wrong?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-606-mother-in-law-arrives?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-607-strong-mother-in-law?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-608-having-a-good-son-in-law?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-609-show-what-you-got",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-610-confronting-the-guardian",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-611-the-great-conspirator",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-612-opening-of-the-assembly?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-613-who-is-commander-of-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-614-best-among-men?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-615-losing-the-first-battle?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-616-anger",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-617-killed-with-a-single-punch?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-618-no-martial-virtue",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-619-dead-men-tell-no-tales?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-620-finding-dominic",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-621-things-changed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-622-blood-for-blood?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-623-superior-state?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-624-guns-are-scrap-metal?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-625-abolishing-the-martial-arts-association",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-626-the-assemblys-dark-secret?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-627-too-out-of-touch?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-628-lost-all-money",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-629-cant-find-my-way?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-630-unruly?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-631-solve-confusion?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-632-bribing-commander-of-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-633-official-investigation?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-634-each-to-his-own-fate?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-635-halfway-there?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-636-phantom-appear",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-637-the-defeat-of-the-troops?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-638-going-to-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-639-the-real-purpose",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-640-mother-and-daughter-arrested",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-641-a-feast-of-humanity",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-642-the-wrath-of-the-god-of-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-643-scared-to-death",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-644-leo-injured?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-645-war-weapons?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-646-i-am-commander-of-wyverns",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-647-joining-the-phantom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-648-leo-takes-a-beating",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-649-widowed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-650-you-assist?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-651-beating-hunter?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-652-death-list?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-653-in-the-funeral",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-654-im-not-dead-yet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-655-retreating-to-the-next-level?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-656-impure-hearts",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-657-the-imperial-family-of-pompeii",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-658-bullying-your-daughter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-659-candy-of-high-price",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-660-you-have-to-grow-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-661-loving-each-other",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-662-scaring-the-family-head-to-tears?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-663-leos-origin-i",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-664-leos-origin-ii?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-665-changing-seats",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-666-security-company?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-667-pompeii-captain?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-668-greetings-miss",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-669-the-bell-clan-of-valenham?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-670-three-phone-calls",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-671-there-families-gather",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-672-one-after-another",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-673-come-for-me?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-674-terrifying-background",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-675-scare-his-father-in-law",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-676-cant-reverse-the-car?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-677-its-an-intruder?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-678-being-treated-as-a-prisoner",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-679-meeting-again",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-680-the-ultimate-beauty?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-681-you-are-a-disgrace",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-682-five-years-of-resentment?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-683-the-royal-family-bows-down?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-684-ill-just-stand",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-685-miss-holmes?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-686-its-a-tomboy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-687-a-blatant-confession",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-688-i-love-older-man",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-689-old-commander-of-wyverns-comes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-690-inept-advise",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-691-birthday-present?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-692-a-three-year-old-child?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-693-the-living-sentenced-to-death?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-694-hunters-identity?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-695-change-of-ownership?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-696-identity-exposed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-697-encountering-expulsion",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-698-leaving-hendersons",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-699-homeschooling?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-700-twin-sisters",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-701-you-cant-compete",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-702-avenging-the-son?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-703-bullying-by-force",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-704-dongcheng-hutong?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-705-pointing-the-way?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-706-into-the-crystal-palace",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-707-regaining-pride?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-708-waiting-five-minutes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-709-origami-planes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-710-a-new-beginning?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-711-one-dragon-two-phoenixes?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-712-i-use-ant-credit-pay",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-713-infinite-balance?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-714-creating-commerce-maestro?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-715-daughter-got-the-lot?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-716-shady-explosions?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-717-trouble-comes-out-of-mouth",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-718-money-first",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-719-losses-or-profits?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-720-falling-at-blooming-time?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-721-commerce-maestro-appears?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-722-fear-spreads?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-723-digging-in?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-724-entering-the-villa",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-725-calling-the-property-manager",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-726-money",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-727-regaining-the-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-728-the-appearance-is-not-the-same?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-729-date-with-me",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-730-wisdom-of-the-woman",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-731-im-really-not-sick",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-732-the-truth-comes-out",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-733-the-situation-of-the-spencer-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-734-disappearing",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-735-what-happened",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-736-dirty-little-girl",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-737-betraying-each-other",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-738-hungry-wolves-pounce?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-739-mountain-club",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-740-seek-for-truth",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-741-abandon-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-742-a-bowl-of-barley-noodles",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-743-the-chip-bomb?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-744-delicate-relationships",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-745-the-pact",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-746-the-tomb-of-hunters?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-747-paying-homage-to-late-mother",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-748-apology-after-the-year?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-749-making-an-example-of?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-750-sympathy-for-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-751-kiss-and-set-an-example?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-752-her-student",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-753-the-hijacking-of-the-royal-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-754-the-royal-family-defends?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-755-flying-flowers-and-picking-leaves",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-756-how-can-i-dispel-my-anger?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-757-demonic-words-confuse-people?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-758-really-afraid-of-death?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-759-general-association-of-martial-arts?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-760-the-two-great-instructors",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-761-sharons-strength?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-762-the-touchstone?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-763-show-some-respect?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-764-get-gray-hair-overnight",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-765-medical-saint-recognizes-his-master?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-766-buy-me-a-drink?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-767-the-return-of-nadine",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-768-retreating-to-the-background?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-769-invitation-of-the-cohen-clan?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-770-the-arrival-of-the-imperial-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-771-a-world-of-difference",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-772-nothing-more-than-that",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-773-patriarch-power",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-774-long-gone",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-775-your-origin?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-776-origin-of-the-name?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-777-identity-revealed?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-778-a-grasshopper-on-a-string?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-779-not-a-penny-to-give?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-780-change-of-ownership?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-781-wish-me-happiness",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-782-the-bride-loses-her-virginity",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-783-the-marriage-wager",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-784-hello-mr-cohen?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-785-trapped-dragon?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-786-the-scapegoat",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-787-storm-comes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-788-reactions-from-all-sides",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-789-the-heavens-tremble?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-790-depend-on-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-791-the-sky-is-falling",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-792-the-cuckoo-cries-for-blood?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-793-leo-is-dead",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-794-xiangzhuang?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-795-intentions?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-796-really-dead",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-797-returning-to-the-wyverns?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-798-all-alone?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-799-school-celebration-events?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-800-support-leo?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-801-saints-in-the-world?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-802-sitting-and-enjoying?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-803-memorial-names?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-804-i-miss-my-mother?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-805-want-to-take-revenge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-806-a-wish-unfulfilled?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-807-sending-money-to-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-808-hes-alive",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-809-the-greatest-love",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-810",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-811-the-siblings",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-812-the-eve-of-dawn",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-813-negotiations-break-down?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-814-the-dragons-soul-never-dies?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-815-sharon-was-captured?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-816-the-return-of-leo?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-817-one-vs-ten-thousand",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-818-things-cant-happen-again?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-819-ambitious-layout?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-820-go-to-the-hotel",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-821-treasure-girl",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-822-base-on-the-mask",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-823-catching-adultery-in-the-act",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-824-second-class-bastard",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-825-she-came-for-revenge",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-826-i-dont-want-to",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-827-the-big-picture-is-set?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-828-the-war-begins?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-829-ten-guildchiefs?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-830-shocking-the-house?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-831-guilty-with-it?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-832-wedding-termination?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-833-the-great-righteousness?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-834-the-devil",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-835-father-of-the-imperial-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-836-killing-enemy?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-837-maxwells-father?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-838-the-truth?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-839-lydia-solves-the-case",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-840-like-a-shadow",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-841-the-saintess-recruits-a-son-in-law",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-842-one-body-two-lives",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-843-human-traffickers",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-844-a-tiger-in-a-cage",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-845-the-ferocious-tiger-comes-out-of-the-cage",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-846-unexplained-disappearance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-847-reversal",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-848-the-snake-returns-to-its-nest",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-849-the-prehistoric-giant-snake",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-850-cleverly-disguised?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-851-sisters-kill-each-other?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-852-surpassing-my-sister",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-853-sisterly-confrontation",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-854-conspiring?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-855-joining-the-phantom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-856-wildfire-without-end",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-857-lydia-is-pregnant",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-858-the-one-man-royal-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-859-my-surname-is-not-henderson?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-860-false-marriage-i?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-861-false-marriage-ii",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-862-the-truth-about-phantom?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-863-the-end-of-the-alliance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-864-a-game-of-life-and-death",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-865-leo-is-coming",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-866-seeing-the-smallest-things?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-867-win-the-game",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-868-my-domain?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-869-inner-monologue?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-870-fair-play",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-871-the-master-behind-the-scenes",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-872-the-death-of-olly",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-873-thirty-merits?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-874-changing-the-name-to-leo-newman",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-875-a-blow-to-kill?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-876-guardian-of-the-west?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-877-youre-not-him",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-878-the-commander-of-wyverns-is-too-strong?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-879-rather-be-a-chicken-head?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-880-the-lord-of-s-city?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-881-missing-my-parents",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-882-he-is-the-saviour?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-883-buddha-in-the-heart?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-884-the-skeleton-queen?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-885-exit-the-phantom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-886-tigers-and-wolves-working-together",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-887-the-mask-of-hypocrisy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-888-waiting-for-someone",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-889-toyo",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-890-the-death-chase",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-891-lydia-got-rescue",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-892-the-reappearance-of-hunter?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-893-the-building-will-fall?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-894-meet-dominic-at-last",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-895-cloning-the-body?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-896-angry-counterattack?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-897-the-pain-of-losing-life",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-898-cat-and-mouse",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-899-burying-with-her",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-900-the-wrath-of-the-god-of-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-901-destruction",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-902-turning-the-gun?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-903-missing-body",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-904-do-you-love-him",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-905-sharon-regrets",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-906-the-phantom-is-furious?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-907-flirt",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-908-the-pain-of-the-phantom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-909-talking-too-much?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-910-the-long-winded-woman",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-911-relationship-exposed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-912-helicopter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-913-the-queen-arrives",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-914-never-forgive",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-915-goddess-of-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-916-the-imperative",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-917-intolerable?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-918-i-lied-to-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-919-princess-aria?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-920-save-my-son-first?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-921-stopping-halfway",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-922-severe-torture",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-923-the-legendary-killer",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-924-strength-crushing",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-925-revenge-plan?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-926-inevitably",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-927-a-world-for-two",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-928-enemies-encounter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-929-failed-raid",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-930-youve-been-beaten?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-931-self-disposal",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-932-alfie-osbourne",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-933-malice-at-the-door",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-934-fear-of-princess-aria",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-935-giving-you-a-chance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-936-a-secret-visit?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-937-the-arrogant-otis",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-938-cant-survive",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-939-secret-of-the-imperial-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-940-the-final-advent-of-the-imperial-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-941-arrival-at-the-cohens",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-942-a-match?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-943-making-light-of-the-situation?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-944-peace-is-the-key?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-945-the-eerie-backyard?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-946-intentions-of-the-cohen-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-947-martial-competition-of-the-imperial-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-948-engaging-in-black-technology?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-949-whereabouts-is-unknown?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-950-leos-aunt",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-951-aunt",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-952-lewis-obrien?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-953-clementines-battle?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-954-first-battle-of-ashley-cohen?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-955-a-blow-to-the-enemy?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-956-i-fight-for-the-moon-vein?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-957-heavenveins-provocation?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-958-not-self-contained",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-959-the-moon-vein-wont-work?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-960-princess-tiana?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-961-mothers-love-is-great?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-962-clementines-determination?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-963-the-people-of-the-henderson-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-964-womens-fight",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-965-inexplicable?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-966-defeat-sean?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-967-the-angry-family-head?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-968-the-situation-is-out-of-control",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-969-rampage?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-970-mother-in-law-intervenes?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-971-the-heirs",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-972-mothers-love?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-973-internal-affairs-of-the-white-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-974-little-mind",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-975-pride-of-place?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-976-violet-came-to-the-pompeii-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-977-dual-executive-officers",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-978-moon-vein-ancient-books",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-979-cousin-is-jealous",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-980-entrance-competition",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-981-positive-boxing-kills?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-982-support-him?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-983-edisons-threat?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-984-alone-in-the-battle?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-985-pretending?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-986-silver-needle-sanction?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-987-charles-begs-for-mercy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-988-the-man-behind-the-curtain?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-989-soul-fixing-pearl?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-990-two-families-at-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-991-provocation?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-992-the-people-of-toyo?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-993-leo-to-the-rescue",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-994-getting-into-trouble?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-995-climbing-to-the-door?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-996-taking-your-life",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-997-cheating-again?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-998-finally-came?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-999-acting-as-an-undercover-agent",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1000-inner-strength-recovery",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1001-pressing-acupuncture-points",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1002-the-princess-apologizes?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1003-two-women-one-show",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1004-a-man-and-two-women?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1005-going-with-the-flow?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1006-the-arrival-of-the-imperial-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1007-the-princess-to-the-rescue-again",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1008-sisters-meet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1009-and-the-situation-in-the-country?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1010-i-dont-believe-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1011-please-trust-me",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1012-one-against-two",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1013-the-prince-is-thwarted?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1014-finding-the-killer?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1015-negotiating-for-reinforcements?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1016-happen-again?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1017-encounter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1018-proceed-with-caution",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1019-sell-the-dummy?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1020-inviting-the-enermy-in",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1021-the-princes-fear?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1022-the-prince-seeks-an-appointment?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1023-control-by-all-means",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1024-making-a-deal?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1025-useless-work",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1026-the-mighty-devils-sword?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1027-devils-sword-devouring-the-owner?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1028-pompeii-general?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1029-making-a-friend",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1030-the-family-head-prays?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1031-master-and-disciple-reunited",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1032-leos-father?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1033-mighty-strength",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1034-just-thinking-of-his-mother?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1035-aunts-mockery",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1036-ask-your-son",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1037-my-good-brother?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1038-the-immortal-bird?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1039-the-new-head-of-the-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1040-malicious-threats",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1041-where-does-the-internal-energy-come-from?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1042-the-hot-pursuit",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1043-informant?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1044-its-my-friend",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1045-a-rare-rapport?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1046-the-position-of-family-head?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1047-assassination-list?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1048-the-prince-seeks-help?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1049-here-the-treasure?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1050-not-succeeding-the-throne?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1051-sudden-change-in-belly",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1052-the-generals-visit?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1053-teach-me-martial-arts",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1054-murder-hired-with-big-money?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1055-edisons-goodwill?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1056-three-women",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1057-franklin-kelly?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1058-hes-a-soldier?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1059-want-to-kill-him?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1060-inner-strength-storms-up?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1061-false-threats",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1062-sudden-death-of-franklin?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1063-the-heavenly-gods-descend?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1064-insufficient-success?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1065-senior-assassin?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1066-im-not-the-one-you-want?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1067-the-generals-secret-visit",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1068-protecting-you-for-some-time?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1069-a-strange-woman?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1070-edison-convinced?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1071-the-awkward-four-people",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1072-marriage-joke",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1073-none-of-your-business",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1074-evenly-matched",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1075-assassination-opportunities",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1076-abolishing-martial-arts",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1077-meeting-in-the-woods?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1078-caitlins-martial-arts?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1079-taught-by-family-members?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1080-temporary-homecoming",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1081-taking-you-home",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1082-see-eloise-again",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1083-taking-away-ariella",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1084-strange-tone",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1085-meet-her-mother-in-law?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1086-my-daughter-in-law",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1087-returning-to-the-spencer-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1088-the-target",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1089-catching-caitlin?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1090-innocent-girl",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1091-organizations-ambitions?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1092-in-the-battle?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1093-admit-defeat",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1094-jungle-trivia",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1095-got-something-on-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1096-heartfelt-reluctance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1097-training-places",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1098-reactions-from-all-sides?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1099-the-day-of-opening?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1100-eloise-on-misson?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1101-instructor-adam?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1102-the-knockout-system?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1103-in-case-of-winning?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1104-the-assassination-plan",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1105-being-accosted",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1106-death-threats",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1107-magnificent-words?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1108-leo-killed-him-in-seconds?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1109-border-horizon",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1110-shattered-to-pieces?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1111-find-out?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1112-the-book-depository",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1113-who-is-black-dragon",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1114-where-is-leo?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1115-late-night-action?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1116-drinking-soup?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1117-assassination-of-adam?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1118-students-rise-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1119-professional-killer",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1120-i-am-tiana",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1121-help-me-take-revenge?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1122-provoking-the-imperial-family?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1123-killing-princess-spencer?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1124-old-ghost",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1125-hollowing-out-heart",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1126-bad-news-of-death?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1127-father-son-tacit-understanding?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1128-pressure-from-above?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1129-resisting-to-the-end?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1130-wry-smile?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1131-father-and-son-together?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1132-theres-no-need-to-beat-you-up?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1133-sneak-up?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1134-taking-pills?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1135-fierce-bear",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1136-who-says-a-woman-is-inferior-to-a-man",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1137-bear-keeps-her-word?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1138-phantoms-project?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1139-independent-students",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1140-one-day-as-a-teacher?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1141-the-mysterious-power?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1142-elemental-god-generals?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1143-im-disappointed?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1144-the-imperial-family-breaks-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1145-strangling-in-the-cradle",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1146-going-to-teach-students",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1147-become-senior?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1148-element-fire-goes-to-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1149-senior-to-the-rescue?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1150-to-the-base-camp?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1151-masters-debt-paid-by-apprentice?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1152-the-five-elements-descend?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1153-finding-a-master?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1154-giving-you-a-weapon?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1155-leos-friend?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1156-orions-arrival?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1157-i-have-a-solution?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1158-waiting-for-the-strong?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1159-regans-assassination?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1160-doubting-strength?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1161-training-institute-riot?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1162-assassination-clues?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1163-act-separately?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1164-rohan-got-killed?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1165-centipede-murderer",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1166-ive-come-back-to-help-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1167-giving-an-account?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1168-the-return-of-bear?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1169-bear-arrives?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1170-eloises-favor?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1171-three-men-besieged",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1172-someone-wants-to-kill-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1173-going-to-your-house?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1174-i-want-to-live-near-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1175-killer-attack",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1176-the-formation-of-flying-needles",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1177-the-power-of-the-devils-realm?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1178-killing-intent-suppression",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1179-you-are-the-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1180-element-water?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1181-element-water-is-bribed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1182-planning-to-guard-the-training-institute?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1183-a-look-at-the-terrain?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1184-lets-fight-element-water?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1185-come-and-get-me?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1186-element-water-fouls?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1187-the-unqualified-element-gold?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1188-defeat-the-magic-ring",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1189-identity-disclosure",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1190-the-wrath-of-the-commander-of-wyverns",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1191-two-armies-at-war?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1192-the-devil-dominic",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1193-the-commander-of-wyverns-is-defeated",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1194-turning-defeat-into-victory?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1195-the-pompeii-dragon-flag-at-the-highest?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1196-dealing-with-the-aftermath",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1197-lydias-best-friend",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1198-foreign-boyfriend?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1199-the-queens-assassination?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1200-operational-plans",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1201-abandoning-resistance",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1202-killing-pirates-in-seconds?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1203-desert-island-sniping?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1204-the-killing-angels?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1205-fortune-telling-master?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1206-acting-alone?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1207-turning-defeat-into-victory?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1208-the-witch-of-the-west",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1209-undersea-mermaids",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1210-a-battle-at-the-bottom-of-the-sea",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1211-foreseeing-danger",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1212-false-blue-rose",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1213-midnight-fright",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1214-a-battle-to-the-death",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1215-detonating-the-ship?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1216-caught-in-the-devils-cave?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1217-the-hanging-coffin-at-the-top-of-the-mountain?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1218-there-is-a-solution?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1219-midnight-sniping?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1220-the-real-and-fake-leo?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1221-stimulating",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1222-chasing-and-killing",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1223-harriets-husband",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1224-killing-her-lover-in-anger",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1225-scientific-researchers?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1226-seizing-the-fort-barbette?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1227-fierce-gun-battle",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1228-commander-of-wyverns-defeated",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1229-killing-skeletons-in-fury",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1230-destructive-strike",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1231-exterminating-pirates?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1232-returning-in-triumph?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1233-malicious-booking",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1234-bragging-mr-cunningham",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1235-ask-a-lot",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1236-beat-them-up",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1237-cultivate-immortality-resort?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1238-pretending-to-be-weak",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1239-laying-out-a-takedown",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1240-his-heart-is-not-here?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1241-see-you-later",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1242-warm-moments",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1243-takemoto-nesin",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1244-going-to-toyo",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1245-takeshi-martial-school",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1246-a-huge-stir",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1247-delivering-a-letter-of-battle",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1248-striking-with-a-willow",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1249-seeing-alyssa",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1250-the-love-of-a-puppet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1251-the-sword-god-of-toyo",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1252-yagyu-piaosu",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1253-paying-homage-to-mmaster",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1254-wrong-kidnapping",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1255-cindy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1256-sumo-wrestling-master",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1257-shameless",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1258-one-move-to-kill-in-seconds",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1259-strange-sword-technique",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1260-terrible-strength",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1261-defeat-them-again",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1262-betting-on-willow",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1263-sweeping-armies",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1264-the-emperors-secret-visit",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1265-sword-god-of-toyo",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1266-brothers-conspire?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1267-nine-dragons-in-pompeii?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1268-public-opinion-pressure?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1269-hijacking-in-the-street",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1270-save-emilia-on-motorbike?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1271-lydia-was-beaten",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1272-cruel-men",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1273-the-hospital-wont-treat-you?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1274-the-hero-shed-tears",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1275-odas-sister",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1276-oda-mountain-villa",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1277-the-origin?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1278-oda-shows-her-love",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1279-family-past",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1280-subjected-to-much-indignity",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1281-christ",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1282-reversal-of-situation",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1283-operation",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1284-a-kind-lie",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1285-jealousy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1286-birthday-party",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1287-a-gift",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1288-the-nail-in-the-eye",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1289-expelled-from-the-hospital?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1290-domain-lord-got-humiliated",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1291-sad-parting",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1292-the-sorrows-of-the-oda-jun",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1293-inviting-domain-lord-again?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1294-reunion-banquet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1295-solving-the-problem",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1296-goddess-of-business",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1297-the-goddess-arrives?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1298-vicious-interception",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1299-my-man?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1300-conspiracy-love",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1301-feeling-guilty",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1302-extremely-horrible?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1303-the-greatest-righteousness",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1304-husband-and-wife-rift",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1305-commander-of-wyverns-roars",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1306-the-queens-plan",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1307-two-women-together",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1308-many-sword-gods",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1309-martial-school-brawl",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1310-shamelessly-playing-rascal",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1311-a-group-of-rookies",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1312-swords-slashing?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1313-set-the-battle",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1314-the-origin-of-martial-arts",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1315-one-move-to-stop-the-enemy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1316-failure-again",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1317-grim-smile",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1318-destroying",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1319-zhus-resort?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1320-alyssa-takes-the-throne?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1021-yagyu-piaoxue",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1322-becoming-a-father",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1323-control-him",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1324-sisters-on-the-same-stage",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1325-gossip-nadine",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1326-he-daughter-of-sword-god",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1327-flashy-moves",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1328-his-clothes-split",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1329-another-sneak-attack?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1330-yagyu-piaoxue-lost",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1331-dusty-sword",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1332-sword-god-came-back",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1333-popular?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1334-ten-million-dollars",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1335-clever-ariella",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1336-behind-the-conspiracy?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1337-sword-gods-shot?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1338-when-rainstorm-was-coming",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1339-the-great-war",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1340-boxing",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1341-drugs",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1342-the-mad-sword-god",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1344-take-its-consequence?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1345-encircle-and-suppress",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1346-phantom",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1347-phantoms-lair?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1348-the-death-of-harriet",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1349-ambush",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1350-anthony",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1351-air-missiles",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1352-base-destroyed",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1353-yagyu-junhua",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1354-defeat-the-martial-arts-school",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1355-a-vicious-fight-in-the-water",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1356-kidnapped",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1357-deadly-fighting",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1358-turn-the-tide?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1359-sword-skills",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1360-master-sword?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1361-death-of-sward-master?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1362-time-bomb?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1363-visible-man?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1364-interrogation",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1365-will-i-lose",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1366-dragon-sword",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1367-kill-yagyu-junhua",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1368-adopting-god-daughter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1369-kidnapping?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1370-angry-battle-with-invisible-man",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1371-deadly-fight",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1372-killing-you",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1373-ambush?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1374-eliminate-the-enemy",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1375-anika",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1376-the-hero-defeated-tigers",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1377-an-eye-for-an-eye",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1378-clones-of-leo",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1379-fighting-the-clones",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1380-kill-phantom-in-anger",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1381-the-strange-maggie",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1382-scrambling-for-the-helicopter",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1383-the-underground-city?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1384-black-demon",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1385-make-a-clean-sweep",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1386-foreign-conquest",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1387-a-vicious-fight-in-the-casino",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1388-destroy-the-casino",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1389-attack?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1390-engagement-of-cecil",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1391-the-perish-of-the-walker-family",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1392-the-death-of-ariella",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1393-ariellas-tomb?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1394-purchasing-a-new-car",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1395-drive-home-with-the-new-car",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1396-wedding?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1397-tomb-sweeping-on-winter-solstice?subsite&#x3D;1",
    "https://noveldrama.org/noveldrama/supreme-mars/chapter-1398-the-end"
  ]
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
