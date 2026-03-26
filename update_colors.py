import os, re
root = r'c:\Users\HP\Downloads\Portfolio'
patterns = [
    (r'from-slate-50\s+via-blue-50\s+to-indigo-100', 'from-rose-50 via-emerald-50 to-purple-100'),
    (r'dark:from-gray-900\s+dark:via-blue-950\s+dark:to-indigo-950', 'dark:from-slate-950 dark:via-emerald-950 dark:to-purple-950'),
    (r'\b(from|via|to)-blue-(\d{1,3})(/\d+)?\b', r'\1-emerald-\2\3'),
    (r'\b(text|bg|border|ring|shadow|focus:ring)-blue-(\d{1,3})(/\d+)?\b', r'\1-emerald-\2\3'),
    (r'dark:(text|bg|border|ring|shadow)-blue-(\d{1,3})(/\d+)?', r'dark:\1-emerald-\2\3'),
    (r'hover:(text|bg|border|ring|shadow)-blue-(\d{1,3})(/\d+)?', r'hover:\1-emerald-\2\3'),
    (r'\b(from|via|to)-cyan-(\d{1,3})(/\d+)?\b', r'\1-fuchsia-\2\3'),
    (r'\b(text|bg|border|ring|shadow)-cyan-(\d{1,3})(/\d+)?\b', r'\1-fuchsia-\2\3'),
    (r'hover:(text|bg|border|ring|shadow)-cyan-(\d{1,3})(/\d+)?', r'hover:\1-fuchsia-\2\3'),
    (r'dark:(text|bg|border|ring|shadow)-cyan-(\d{1,3})(/\d+)?', r'dark:\1-fuchsia-\2\3'),
    (r'\b(from|via|to)-indigo-(\d{1,3})(/\d+)?\b', r'\1-purple-\2\3'),
]
for subdir, dirs, files in os.walk(root):
    for fname in files:
        if fname.endswith(('.jsx', '.js')):
            path = os.path.join(subdir, fname)
            with open(path, 'r', encoding='utf-8') as f:
                txt = f.read()
            new = txt
            for pat, repl in patterns:
                new = re.sub(pat, repl, new)
            if new != txt:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new)
print('done')
