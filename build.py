import os, shutil
import datetime
from email.utils import format_datetime

CONFIG = {
            "source": "img/comic",
            "secondary": "img/art",
            "target": "comic",
            "date": "data/date.txt",
            "captions": "data/captions.txt"
}

# TODO: will die if name/caption has <>
def buildComicPages():
    def file_sorter(name):
        name = ".".join(name.split(".")[:-1])
        number = name.split("-")[0]
        try:
            return int(number)
        except:
            return -1

    with open("template/comic.html", "r") as f:
        template_html = f.read()

    info = CONFIG
    if True:
        if os.path.isdir(info["target"]):
            shutil.rmtree(info["target"])
        os.mkdir(info["target"])

        with open(info["captions"], "r") as f:
            captions_file = f.readlines()
        with open(info["date"], "r") as f:
            date_file = f.readlines()
        with open("template/item.xml", "r") as f:
            rss_item_template = f.read()
        
        list_html = ""
        gallary_html = ""
        
        rss_body = "" 
        content_files = [f for f in os.listdir(info["source"]) if file_sorter(f) > 0]
        content_files.sort(key=file_sorter)
        art_content_files = {}
        for extraimg in os.listdir(info["secondary"]):
            if file_sorter(extraimg) > 0:
                art_content_files[file_sorter(extraimg)] = extraimg

        for img_filename in content_files:
            if not (".png" in img_filename or ".jpg" in img_filename or ".jpeg" in img_filename):
                continue
            number = file_sorter(img_filename)
            if number <= 0:
                continue
            caption_text = captions_file[number-1].rstrip() if number <= len(captions_file) else ""
            date_text = date_file[number-1].rstrip() if number <= len(date_file) else ""

            art_img_filename = "$artSRC"
            if number in art_content_files:
                art_img_filename = art_content_files[number]
            print(img_filename, art_img_filename)
            
            name = ".".join(img_filename.split(".")[:-1])  # 1-the-thing
            displayName = ""                           # The Thing
            for part in name.split("-")[1:]:
                displayName += part[0].upper() + part[1:] + " "
            displayName = displayName.rstrip()

            full_html = template_html \
                                    .replace("$SRC", "/{}/{}".format(info["source"], img_filename)) \
                                    .replace("$artSRC", "/{}/{}".format(info["secondary"], art_img_filename)) \
                                    .replace("$CAPTION", caption_text) \
                                    .replace("$NUMBER", str(number)) \
                                    .replace("$NAME", displayName)
            list_html += '<a href="/{0}">{0}. {1} ({2})</a>\n'.format(number, displayName, date_text)
            gallary_html += '<a href="/{0}"><img src="/{3}/{1}" title="{5}: {2} - {4}" alt="{2}(comic)"></a> \n'.format(number, img_filename, displayName, info["source"], caption_text, date_text)

            if number == 1:
                full_html = full_html.replace("$PREV", '<a href="#" class="dull">←</a>')
            else:
                full_html = full_html.replace("$PREV", '<a href="/{}">←</a>'.format(number - 1))
            
            if number == len(content_files):
                full_html = full_html.replace("$NEXT", '<a href="#" class="dull">→</a>')
            else:
                full_html = full_html.replace("$NEXT", '<a href="/{}">→</a>'.format(number + 1))                

            target_path = info["target"] + "/" + str(number) + ".html"
            with open(target_path, "w") as f:
                f.write(full_html)

            if number == len(content_files):
                shutil.copy(target_path, info["target"] + "/index.html")
            
            rss_body += rss_item_template\
                .replace("$TITLE", displayName)\
                .replace("$NUMBER", str(number))\
                .replace("$PUB_DATE", format_datetime(datetime.datetime.strptime(date_text, "%Y-%m-%d")))\
                .replace("$IMAGE", img_filename)\
                .replace("$CAPTION", caption_text)\
        
        full_html_404 = template_html \
                .replace("$CAPTION", "").replace("$PREV", "").replace("$NEXT", "") \
                .replace("$SRC", "/img/icon/404.png") \
                .replace("$NAME", "Not Found")
        with open(info["target"] + "/404.html", "w") as f:
            f.write(full_html_404)
        
        
        shutil.copytree("img", info["target"] + "/img")
        with open(info["target"] + "/_headers", "w") as f:
            for it in ["/", "/list", "/gallery"]:
                f.write(it + "\n    Cache-Control: no-store\n\n")
        with open(info["target"] + "/_redirects", "w") as f:
            f.write("/comic/gallary /gallery\n")  # i had this typo for 4 years, might as well not break the link
            f.write("/comic/* /:splat\n")

        with open("template/feed.xml", "r") as f:
            rss_feed_template = f.read()
        rss = rss_feed_template\
            .replace("$BUILD_DATE", format_datetime(datetime.datetime.now()))\
            .replace("$ITEMS", rss_body)\
        
        with open(info["target"] + "/feed.xml", "w") as f:
            f.write(rss)
        with open("template/list.html", "r") as f:
            list_template_html = f.read()
        full_list = list_template_html.replace("$LIST", list_html)
        with open(info["target"] + "/list.html", "w") as f:
            f.write(full_list)
        with open("template/gallery.html", "r") as f:
            gallary_template_html = f.read()
        full_gallary = gallary_template_html.replace("$LIST", gallary_html)
        with open(info["target"] + "/gallery.html", "w") as f:
            f.write(full_gallary)


buildComicPages()
