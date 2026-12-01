conf = open('/etc/samba/smb.conf').read()
if '[Progetti]' in conf:
    conf = conf.split('[Progetti]')[0]
conf += """[Progetti]
	path = /i-data/volume1/Progetti
	guest ok = yes
	read only = no
	writable = yes
	browseable = yes
	force user = admin
	force group = root
	create mask = 0777
	directory mask = 0777
	force create mode = 0777
	force directory mode = 0777
	follow symlinks = yes
	strict allocate = yes
"""
open('/etc/samba/smb.conf', 'w').write(conf)
