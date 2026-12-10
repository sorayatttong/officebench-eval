# -*- coding: utf-8 -*-
"""工具库：tqdm, loguru, click"""
import time
from tqdm import tqdm
from loguru import logger
import click

# tqdm 进度条
for i in tqdm(range(10), desc="tqdm progress"):
    time.sleep(0.05)

# loguru 日志
logger.info("Loguru info message")

# click 命令行（模拟）
@click.command()
def cli():
    click.echo("click command")
print("click decorator defined")