#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers"""
from fabric.api import env

do_pack = __import__('1-pack_web_static').do_pack
do_deploy = __import__('2-do_deploy_web_static').do_deploy

env.hosts = ['34.239.103.153', '54.197.38.67']
env.user = 'ubuntu'


def deploy():
    """Creates and distributes an archive to the web servers"""
    archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
