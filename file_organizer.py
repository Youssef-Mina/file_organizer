import os
import shutil

extensions={
    "Images":[".jpg",".png",".jpeg",".gif"],
    "Videos":[".mp4",".mkv"],
    "Audios":[".mp3",".wav"],
    "Documents":[".pdf",".docx",".txt"]
}

folder_path=input("Enter Folder Path: ")

def file_organizer(fpath):
    if not os.path.exists(fpath):
        print("Invalid file Path")
        return
    
    files = os.listdir(fpath)

    for file in files:
        if os.path.isdir(os.path.join(fpath,file)):
            continue

        ex=os.path.splitext(file)[1]
        identified=False
        
        for category in extensions:
            if ex in extensions[category]:

                if not os.path.exists(os.path.join(fpath,category)):
                    os.mkdir(os.path.join(fpath,category))  

                shutil.move(os.path.join(fpath,file),os.path.join(fpath,category))
                print(f"Moved {file} to {category}")
                identified=True
                break
        if not identified:
            if not os.path.exists(os.path.join(fpath,"Others")):
                os.mkdir(os.path.join(fpath,"Others"))
            
            shutil.move(os.path.join(fpath,file),os.path.join(fpath,"Others"))
            print(f"Moved {file} to Others (Couldn't identify file type)")



file_organizer(folder_path)



            


        
