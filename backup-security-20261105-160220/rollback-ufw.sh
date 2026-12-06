#!/bin/sh
/usr/sbin/ufw disable
cp -a /root/deploy/backup-security-20261105-160220/ufw/. /etc/ufw/
cp -a /root/deploy/backup-security-20261105-160220/ufw-defaults /etc/default/ufw
