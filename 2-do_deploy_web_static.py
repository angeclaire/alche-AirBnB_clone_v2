#!/usr/bin/python3
"""Fabric script that distributes an archive to the web servers"""
from fabric.api import env, put, run, settings
from os.path import exists, basename

env.hosts = ['34.239.103.153', '54.197.38.67']
env.user = 'ubuntu'


def do_deploy(archive_path):
    """Distributes an archive to the web servers"""
    if not exists(archive_path):
        return False

    file_name = basename(archive_path)
    name = file_name.split(".")[0]
    release = "/data/web_static/releases/{}".format(name)

    with settings(warn_only=True):
        if put(archive_path, "/tmp/{}".format(file_name)).failed:
            return False
        if run("mkdir -p {}/".format(release)).failed:
            return False
        if run("tar -xzf /tmp/{} -C {}/".format(file_name, release)).failed:
            return False
        if run("rm /tmp/{}".format(file_name)).failed:
            return False
        if run("mv {}/web_static/* {}/".format(release, release)).failed:
            return False
        if run("rm -rf {}/web_static".format(release)).failed:
            return False
        if run("rm -rf /data/web_static/current").failed:
            return False
        if run("ln -s {}/ /data/web_static/current".format(release)).failed:
            return False

    print("New version deployed!")
    return True
