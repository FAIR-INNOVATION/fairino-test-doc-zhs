# 项目标题及版权名称
project = '法奥协作机器人用户手册'
copyright = '2022-2026, 法奥（苏州）机器人技术股份有限公司'
author = '法奥（苏州）机器人技术股份有限公司'
release = '1.0.0' #版本号

# 扩展
extensions = [
    'myst_parser',
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'sphinx_design',
]

templates_path = ['_templates']
exclude_patterns = []

language = 'zh_CN'
locale_dirs = ['locale/']  # 设置本地化数据目录

# 注：在生成html的时候这句话要注释
latex_engine = 'lualatex'

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_css_files = ["custom.css"]
html_logo = '_static/logo.svg'
html_theme_options = {
    'logo_only': True,
}

latex_elements = {
    'preamble': r'''
    \addto\captionsenglish{\renewcommand{\chaptername}{}}
    \usepackage[UTF8, scheme = plain]{ctex}
    \setlength{\headheight}{12.1pt}
    ''',
}