# ctrl + I --> copilot 

# TODO: 
"""
use raw video that will be split info frames and each frame will be processed by two models: object detetction and keypoints detection. 
both models will be fin-tuned on custom data sets 

object detectionn model will detect players, goalkeepers, referees and ball
key ponts detection will detect 32 characteristic points on football pitch --> this will be used for perspective transformation 

detection for all classes except the ball will be passed to tracking assigning, each of them unique tracker ID and tracking their movement on subsequent video frames. 

will use embedding analysis to divide the players into 2 teams,  
"""

#%%
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

image_path = 'project_schema.jpg'
img = mpimg.imread(image_path)
plt.imshow(img)
plt.axis('off')
plt.show()

#%%





#%%