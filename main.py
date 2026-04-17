import sys


def get_next_block(srt_file):
    srt_id = None
    for line in srt_file:
        line = line.strip()
        if len(line) > 0:
            srt_id = line
            break
    if srt_id is None:
        return None
    try:
        timer = next(srt_file)
        if " --> " not in timer:
            raise "Expected timer, found `{}`".format(timer)
    except:
        return None
    content = ''
    for line in srt_file:
        content += line
        line = line.strip()
        if len(line) == 0:
            break
    return {"timer": timer, "content": content}


def write_srt(info, out, srt_id):
    timer = info['timer']
    content = info['content']
    out.write(f"{srt_id}\n{timer}{content}")


def merge_srt_files(srt1, srt2, out):
    pending1 = get_next_block(srt1)
    pending2 = get_next_block(srt2)
    srt_id = 0

    while pending1 is not None or pending2 is not None:
        srt_id += 1
        if pending2 is None or (pending1 is not None and pending1["timer"] < pending2["timer"]):
            write_srt(pending1, out, srt_id)
            pending1 = get_next_block(srt1)
        else:
            write_srt(pending2, out, srt_id)
            pending2 = get_next_block(srt2)


def main():
    if len(sys.argv) < 3:
        print("Expected two `.srt` files")
        return
    with open(sys.argv[1], "r") as srt1:
        with open(sys.argv[2], "r") as srt2:
            out_name = "combined.srt"
            with open(out_name, "w") as out:
                print("writing into `{}`".format(out_name))
                merge_srt_files(srt1, srt2, out)


main()
