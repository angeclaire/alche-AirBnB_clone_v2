#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static"""
from datetime import datetime
from fabric.api import local, settings


def do_pack():
    """Generates a .tgz archive from the contents of web_static"""
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    path = "versions/web_static_{}.tgz".format(now)
    local("mkdir -p versions")
    with settings(warn_only=True):
        result = local("tar -cvzf {} web_static".format(path))
    if result.failed:
        return None
    return path
