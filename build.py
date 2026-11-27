from os import listdir, mkdir
from os.path import isfile, join, isdir
import json, shutil

CONFIG = {
    "gallary": [
        {
            "source": "img/comic",
            "secondary": "img/art",
            "target": "comic",
            "date": "data/date.txt",
            "captions": "data/captions.txt"
        }
    ]
}

def buildComicPages():
    def file_sorter(name):
        name = ".".join(name.split(".")[:-1])
        number = name.split("-")[0]
        try:
            return int(number)
        except:
            return -1

    with open("template/comic.html", "r") as f:
        template_html = "".join(f.readlines())

    for info in CONFIG["gallary"]:
        if not isdir(info["target"]):
            mkdir(info["target"])

        captions_file = open(info["captions"], "r")
        date_file = open(info["date"], "r")

        list_html = ""
        gallary_html = ""

        content_files = [f for f in listdir(info["source"]) if file_sorter(f) > 0]
        content_files.sort(key=file_sorter)
        art_content_files = {}
        for extraimg in listdir(info["secondary"]):
            if file_sorter(extraimg) > 0:
                art_content_files[file_sorter(extraimg)] = extraimg

        for img_filename in content_files:
            caption_text = captions_file.readline().rstrip()
            date_text = date_file.readline().rstrip()

            number = file_sorter(img_filename)
            if not (".png" in img_filename or ".jpg" in img_filename or ".jpeg" in img_filename):
                continue

            art_img_filename = "$artSRC"
            if number in art_content_files:
                art_img_filename = art_content_files[number]
            print(img_filename, art_img_filename)
            
            name = ".".join(img_filename.split(".")[:-1])  # 1-the-thing
            displayName = ""                           # The Thing
            for part in name.split("-")[1:]:
                displayName += part[0].upper() + part[1:] + " "

            meta_html = """
                <title> Thrifty Gnome: $NAME </title>
                <link rel="canonical" href="https://puns.lukegrahamlandry.ca/comic/$NUMBER">
            """.replace("$NAME", displayName).replace("$NUMBER", str(number))

            full_html = template_html.replace("$META", meta_html) \
                                    .replace("$SRC", "/{}/{}".format(info["source"], img_filename)) \
                                    .replace("$artSRC", "/{}/{}".format(info["secondary"], art_img_filename)) \
                                    .replace("$CAPTION", caption_text) \
                                    .replace("$NAME", displayName)
            list_html += '<a href="/{2}/{0}">{0}. {1} ({3})</a>\n'.format(number, displayName, info["target"], date_text)
            gallary_html += '<a href="/{3}/{0}"><img src="/{4}/{1}" title="{6}: {2} - {5}" alt="{2}(comic)"></a> \n'.format(number, img_filename, displayName, info["target"], info["source"], caption_text, date_text)

            if number == 1:
                full_html = full_html.replace("$PREV", '<a href="#" class="dull"> PREV </a>')
            else:
                full_html = full_html.replace("$PREV", '<a href="/{}/{}"> PREV </a>'.format(info["target"], number - 1))
            
            if number == len(content_files):
                full_html = full_html.replace("$NEXT", '<a href="#" class="dull"> NEXT </a>')
            else:
                full_html = full_html.replace("$NEXT", '<a href="/{}/{}"> NEXT </a>'.format(info["target"], number + 1))                

            target_path = info["target"] + "/" + str(number) + ".html"
            with open(target_path, "w") as f:
                f.write(full_html)

            if number == len(content_files):
                shutil.copy(target_path, info["target"] + "/index.html")
                shutil.copy(target_path, "index.html")
        
        captions_file.close()
        date_file.close()
        
        with open("template/list.html", "r") as f:
            list_template_html = "".join(f.readlines())
        full_list = list_template_html.replace("$LIST", list_html)
        with open(info["target"] + "/list.html", "w") as f:
            f.write(full_list)
        with open("template/gallary.html", "r") as f:
            gallary_template_html = "".join(f.readlines())
        full_gallary = gallary_template_html.replace("$LIST", gallary_html)
        with open(info["target"] + "/gallary.html", "w") as f:
            f.write(full_gallary)
        


buildComicPages()
# python3 build.py
# PYTHON_VERSION 3.7
