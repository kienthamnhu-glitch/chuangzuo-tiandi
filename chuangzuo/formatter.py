def format_work(content, work_type):
    """根据作品类型进行统一排版"""
    if work_type == 'lyrics':
        return format_lyrics(content)
    elif work_type == 'novel':
        return format_novel(content)
    elif work_type == 'poem':
        return format_poem(content)
    return content

def format_lyrics(content):
    """歌词排版：段落间空行，每行居中标注"""
    lines = content.strip().split('\n')
    result = []
    for line in lines:
        line = line.strip()
        if line:
            result.append(line)
        else:
            result.append('')  # 保留空行作为段落分隔
    # 合并连续空行
    formatted = []
    prev_empty = False
    for line in result:
        if line == '':
            if not prev_empty:
                formatted.append('')
            prev_empty = True
        else:
            formatted.append(line)
            prev_empty = False
    return '\n'.join(formatted)

def format_novel(content):
    """小说排版：每段首行缩进两个全角空格，段落间保留空行"""
    lines = content.strip().split('\n')
    result = []
    for line in lines:
        line = line.strip()
        if line:
            # 首行缩进（去掉原有缩进，统一加上两个全角空格）
            result.append('　　' + line)
        else:
            result.append('')
    return '\n'.join(result)

def format_poem(content):
    """诗词排版：去除多余空格，每联之间空一行，标点统一"""
    lines = content.strip().split('\n')
    result = []
    for line in lines:
        line = line.strip()
        # 统一标点为全角
        line = line.replace(',', '，').replace('.', '。').replace('?', '？').replace('!', '！')
        if line:
            result.append(line)
        else:
            result.append('')
    # 去掉末尾多余空行
    while result and result[-1] == '':
        result.pop()
    return '\n'.join(result)