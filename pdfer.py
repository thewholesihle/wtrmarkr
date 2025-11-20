from PIL import Image
import os

directoryFiles = os.listdir("./")
imageFileChosen = None
watermarkPos = None

def listFiles(filter):
        for file in directoryFiles:
            if file.endswith(filter):
                print(f'{directoryFiles.index(file)} - {file}')


print("which image do you want to add a watermark to?")
listFiles((".png", ".jpg", ".jpeg"))

while True:
    try:
        # ask user to choose image
        imageFileChosen = int(input("Enter choice > "))


        # ask user to choose watermark position
        print('''
Where would you like to position the watermark ?
        
0 - top right
1 - bottom left
2 - bottom right 
''')
        watermarkPos = int(input("Enter choice >"))

        if imageFileChosen > len(directoryFiles) and imageFileChosen > -1:
            raise "Invalid choice, please select valid choice"
        
        if watermarkPos > 2 and watermarkPos >= 0:
            raise "Invalid choice, please select valid choice"

        break # else end loop, since the answer is valid
    
    except:
        print("Please enter a valid choice")

inputImage = Image.open(directoryFiles[imageFileChosen])
watermark = Image.open("logo-small.png")

# set the positions
bottomRightPos = (inputImage.size[0] - watermark.size[0], (inputImage.size[1] - watermark.size[1]) + 50) 
bottomLeftPos = ((watermark.size[0]) + 50, (inputImage.size[1] - watermark.size[1]) - 50) 
topRightPos = ((inputImage.size[0] - watermark.size[0]) - 50, watermark.size[1]) 

positions = [topRightPos, bottomLeftPos, bottomRightPos]

# put the watermark on the image
print("applying watermark to image...")
inputImage.paste(watermark, positions[watermarkPos], watermark)

# save the edited image
print("saving watermarked image...")
inputImage.save("edited.png") 

# done
print("\ndone!")