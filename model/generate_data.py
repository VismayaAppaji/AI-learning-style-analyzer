import pandas as pd
import random

styles = ['Visual', 'Auditory', 'Reading/Writing', 'Kinesthetic']
data = []

for _ in range(150):
    video_time = random.randint(20, 300)
    article_time = random.randint(10, 300)
    podcast_time = random.randint(10, 300)
    quiz_score = random.randint(0, 100)

    # Label logic
    if video_time > article_time and video_time > podcast_time:
        label = 'Visual'
    elif podcast_time > video_time and podcast_time > article_time:
        label = 'Auditory'
    elif article_time > video_time:
        label = 'Reading/Writing'
    else:
        label = 'Kinesthetic'

    data.append([video_time, article_time, podcast_time, quiz_score, label])

df = pd.DataFrame(data, columns=['video_time', 'article_time', 'podcast_time', 'quiz_score', 'label'])
df.to_csv('data/dataset.csv', index=False)
print("✅ Dummy dataset saved as data/dataset.csv")
