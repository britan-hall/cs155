from datetime import datetime

def writetoerrorlog(inst):
    with open("error_log.txt", 'a', encoding='utf-8') as file:
        line_to_write = f"Unexpected {inst=}, {type(inst)=} on {datetime.now()}\n"
        file.write(line_to_write + '\n')