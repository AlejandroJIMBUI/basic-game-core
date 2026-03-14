import subprocess
from pathlib import Path
from rich import print

def compile():
    name = "basic_game_core"
    sources = ["main.cpp", "lib/console_utils.cpp"]

    # Create directory if it does not exist
    dist_dir = Path("dist")
    dist_dir.mkdir(exist_ok=True)

    output = dist_dir / name

    # Compilation command
    cmd = ["g++", *sources, "-o", str(output)]

    try:
        subprocess.run(cmd, check=True)
        print(f"[green]Compiled:[/green] {output}")
    except subprocess.CalledProcessError:
        print("[red]Compilation error[/red]")
        
def test_compile():
    sources = []
    
    name = input(".exe name: ")
    x = int(input("num of sources: "))
    for i in range(x):
        src_name = input("path and source name (path/src_name): "); sources.append(src_name)

    # Create directory if it does not exist
    dist_dir = Path("test_out")
    dist_dir.mkdir(exist_ok=True)

    output = dist_dir / name

    # Compilation command
    cmd = ["g++", *sources, "-o", str(output)]

    try:
        subprocess.run(cmd, check=True)
        print(f"[green]Compiled:[/green] {output}")
    except subprocess.CalledProcessError:
        print("[red]Compilation error[/red]")


#Main
print("Compilation type: \n1. Dist\n2. Test")
op = int(input("> "))
if op == 1:
    compile()
elif op == 2:
    test_compile()