from os import listdir, mkdir
from os.path import isfile, join, isdir
import json, shutil

CONFIG = {
    "gallary": [
        {
            "source": "img/comic",
            "target": "comic",
        }
    ]
}

def buildComicPages():
    def file_sorter(name):
        number = name.split("-")[0]
        try:
            return int(number)
        except:
            return -1

    with open("comic_template.html", "r") as f:
        template_html = "".join(f.readlines())

    for info in CONFIG["gallary"]:
        if not isdir(info["target"]):
            mkdir(info["target"])

        content_files = [f for f in listdir(info["source"]) if file_sorter(f) > 0]
        content_files.sort(key=file_sorter)
        print(content_files)

        for img_filename in content_files:
            number = file_sorter(img_filename)
            if not ".png" in img_filename:
                continue
            
            name = ".".join(img_filename.split(".")[:-1])  # 1-the-thing
            displayName = ""                           # The Thing
            for part in name.split("-")[1:]:
                displayName += part[0].upper() + part[1:] + " "

            full_html = template_html.replace("$SRC", "/img/comic/" + img_filename).replace("$NAME", displayName)

            if number == 1:
                full_html = full_html.replace("$PREV", '<a href="#" class="dull"> PREV </a>')
            else:
                full_html = full_html.replace("$PREV", '<a href="/comic/{}"> PREV </a>'.format(number - 1))
            
            if number == len(content_files):
                full_html = full_html.replace("$NEXT", '<a href="#" class="dull"> NEXT </a>')
            else:
                full_html = full_html.replace("$NEXT", '<a href="/comic/{}"> NEXT </a>'.format(number + 1))                

            target_path = info["target"] + "/" + str(number) + ".html"
            with open(target_path, "w") as f:
                f.write(full_html)

            if number == len(content_files):
                shutil.copy(target_path, "comic/index.html")
                shutil.copy(target_path, "index.html")



buildComicPages()
# python3 build.py
# PYTHON_VERSION 3.7
