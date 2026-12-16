# W0 环境差异笔记（Windows vs WSL2）

## 1. Python 版本与命令
- Windows 侧：
	版本： 3.14.11
	命令： python

	uv信息：	
		版本： 0.13.16
		命令： C:\Users\Allen\scoop\shims\uv.exe
	
- WSL 侧：
	版本： 3.12.3
	命令： python3(自带）
	
    uv信息： 
		版本： 0.13.17
		命令:  /home/Allen/.local/bin/uv
	

## 2. uv 与 Python 托管位置
- uv 可执行文件位置： wsl 上在： /home/Allen/.local/bin/uv
- uv 托管的 Python 3.11 位置： ~/.local/share/uv/python/
- env-probe 的 .venv 指向： uv绑定的版本 3.11.18

## 3. 项目如何锁定版本：.python-version=3.11 加 .venv 指向 uv 托管的 3.11.18；uv run 走的也是这个，不是系统 3.12。