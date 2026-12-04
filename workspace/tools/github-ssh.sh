#!/bin/sh
# GitHub SSH 经本机 HTTP 代理走 CONNECT 隧道（代理地址与认证运行时从环境变量取，不落盘）
read PH PU PP <<PYEOF
$(python3 -c "
import os,urllib.parse
u=urllib.parse.urlparse(os.environ['https_proxy'])
print(u.hostname, u.username or '', u.password or '')
")
PYEOF
exec socat - PROXY:$PH:ssh.github.com:443,proxyport=3128,proxyauth=$PU:$PP
