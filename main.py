import argparse
from main_actions import init, add, commit, status

def cmd():
    parser = argparse.ArgumentParser("Git clone")

    #introduce subparsers
    subparsers = parser.add_subparsers(dest="command", required=True, title="command" )

    #init
    init_parser = subparsers.add_parser("init")
    
    #add
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("files", nargs="+", help="Add one or more files paths to add (stage)")

    #commit
    commit_parser = subparsers.add_parser("commit")
    commit_parser.add_argument("-m", required=True, dest="message")

    #status # no arguments for now
    status_parser = subparsers.add_parser("status")

    args = parser.parse_args()

    match args.command:
        case "init":
            init_res = init.cmd_init()
            if init_res["error"]:
                print(f"Error initializing Jit: {init_res["error"]}")
            else:
                print("Initialized Jit successfully")
        case "add":
            add.cmd_add(args.files)
        case "commit":
            commit.cmd_commit(args.message)
        case "status":
            status.cmd_status()


cmd()

