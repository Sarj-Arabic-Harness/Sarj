set -eu
mkdir -p ~/sarj-fanar-eight
cd ~/sarj-fanar-eight
tar xzf -
nohup bash -c 'set -eu; sudo systemctl start docker; for i in $(seq 1 50); do nvidia-smi -L >/dev/null 2>&1 && break; sleep 2; done; python3 -u start.py' > bootstrap.log 2>&1 < /dev/null &
echo "bootstrap_pid=$!"
