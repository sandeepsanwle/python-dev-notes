# 🐧 Linux Commands Cheat Sheet

## Navigation
```bash
pwd                 # current directory
ls -la              # list (all, long)
cd /path            # change dir
cd ..               # up one level
cd ~                # home
tree                # directory tree
```

## Files & Directories
```bash
touch file.txt      # create file
mkdir dir           # create dir
mkdir -p a/b/c      # nested
cp src dst          # copy
cp -r src dst       # copy dir
mv src dst          # move/rename
rm file             # delete file
rm -rf dir          # ⚠️ delete dir recursively
```

## Viewing Files
```bash
cat file            # show all
less file           # paged view
head -n 20 file     # first 20 lines
tail -n 20 file     # last 20 lines
tail -f log         # follow live
```

## Search
```bash
grep "text" file
grep -rn "text" .            # recursive + line numbers
find . -name "*.py"
find . -type f -size +10M
which python
```

## Permissions
```bash
chmod +x script.sh
chmod 755 file
chown user:group file
sudo command                 # run as root
```

## Processes
```bash
ps aux | grep python
top                          # live processes
htop
kill <pid>
kill -9 <pid>                # force
jobs; fg; bg
nohup cmd &                  # run detached
```

## System & Network
```bash
df -h                        # disk usage
du -sh dir                   # dir size
free -h                      # memory
curl <url>
wget <url>
ping host
netstat -tulpn               # listening ports
ssh user@host
scp file user@host:/path
```

## Pipes & Redirection
```bash
cmd1 | cmd2                  # pipe
cmd > file                   # overwrite
cmd >> file                  # append
cmd 2> err.log               # stderr
cmd | tee file               # display + save
```

## Environment
```bash
echo $PATH
export VAR=value
env
source script.sh
```

---

[⬅️ Back to Cheat Sheets](./README.md)
