"""
hbwiki - create wiki pages for each of the components inside a honey-badger BADGERFILE.
"""
import os
import json


def main(badgerfile):
    badger_folder = os.path.abspath(os.path.dirname(badgerfile))
    print("badger_folder: {badger_folder}".format(**locals()))
    with open(badgerfile, "r") as badger_fp:
        badger_dict = json.load(badger_fp)
    assembly = badger_dict["name"] + ".ghpy"    
    for component in badger_dict["components"]:
        write_component(component, badger_folder, assembly)


def write_component(component, badger_folder, assembly):
    this_folder = os.path.dirname(__file__)
    component_name = component["name"]
    wiki_file = os.path.join(this_folder, component_name.replace(" ", "-") + ".md")    
    
    print("writing component: {component} --> {wiki_file}".format(component=component_name, wiki_file=wiki_file))
    with open(wiki_file, "w") as wiki_fp:
        wiki_fp.write(create_md_table(
            [["Icon", "Name", "ID", "Category", "Subcategory"],
            [create_icon(badger_folder, component["icon"]), component_name, component["abbreviation"], 
             component["category"], component["subcategory"]]]))
        wiki_fp.write(create_header("Description"))
        wiki_fp.write(create_paragraph(component["description"]))
        
        # inputs
        wiki_fp.write(create_header("Inputs"))
        inputs = [["Name", "ID", "Description", "Type"]]
        inputs.extend([i["name"], i["nick-name"], i["description"], i["type"]]
                    for i in component["inputs"])
        wiki_fp.write(create_md_table(inputs))

        # outputs
        wiki_fp.write(create_header("Outputs"))
        outputs = [["Name", "ID", "Description", "Type"]]
        outputs.extend([i["name"], i["nick-name"], i["description"], i["type"]]
                    for i in component["outputs"])
        wiki_fp.write(create_md_table(outputs))

        wiki_fp.write(create_header("Example"))
        wiki_fp.write(create_paragraph("TODO: find this component in an example file / create an example file"))

        wiki_fp.write(create_header("See also"))
        wiki_fp.write(create_list("TODO: link to similar / collaborating components"))

        wiki_fp.write(create_header("Developer info"))
        source = find_source(badger_folder, component["main-module"])
        wiki_fp.write(create_list(
            "Assembly: `{}`".format(assembly), 
            "Source: `{}`".format(source)))


def create_md_table(data):
    """
    data is a list of rows, each row is a list of (text) columns. Figure out the max width of
    each column, write out the header row using " | " to separate columns.
    write header separater (" | ------ | ") and then each row.
    """
    colwidths = [len(c) for c in data[0]]
    for row in data[1:]:
        for c in range(len(colwidths)):
            colwidths[c] = max(colwidths[c], len(row[c]))

    # print out header row
    header = "| " + " | ".join(pad(data[0][c], colwidths[c]) for c in range(len(colwidths))) + " |"
    sep = "| " + " | ".join(pad("", colwidths[c], "-") for c in range(len(colwidths))) + " |"
    rows = [
        ("| " + " | ".join(pad(row[c], colwidths[c]) for c in range(len(colwidths))) + " |")
        for row in data[1:]
    ]
    return "\n".join([header, sep, "\n".join(rows), "\n"]).encode("utf-8")

def create_header(s, depth="##"):
    return "\n{depth} {s}\n".format(s=s, depth=depth).encode("utf-8")

def create_paragraph(s):
    return "\n{s}\n".format(s=s).encode("utf-8")

def create_list(*items):
    return "\n" + "\n".join("- " + i for i in items) + "\n"

def create_icon(badger_folder, icon):
    this_folder = os.path.dirname(__file__)
    icon_path = os.path.join(badger_folder, icon)
    wiki_icon_path = os.path.join("images", "feature-description", icon)
    wiki_abs_icon_path = os.path.join(this_folder, wiki_icon_path)
    
    if not os.path.exists(wiki_abs_icon_path):
        import shutil
        shutil.copyfile(icon_path, wiki_abs_icon_path)
    return "![icon]({wiki_icon_path})".format(wiki_icon_path=wiki_icon_path)

def pad(s, width, padwith=" "):
    assert len(s) <= width
    return s.encode("utf-8") + padwith * (width - len(s))

def find_source(badger_folder, main_function):
    """
    return the relative source folder - the one starting with "src/"
    """
    stack = []
    path, last = os.path.split(badger_folder)
    while last != "hive":
        stack.append(last)
        path, last = os.path.split(path)
    dirs = reversed(stack)
    return "/".join(dirs) + "/{main_function}.py".format(main_function=main_function)

    

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        badgerfile = sys.argv[1]
        main(badgerfile)
    else:
        print("USAGE: ipy.exe hbwiki BADGERFILE")
        sys.exit(1)