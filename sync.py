import os
from repo_dir_sync import LibRepo, OtherRepo

r = LibRepo("src/interprompt", "interprompt")
r.add(OtherRepo("serena", "serena", os.path.join("O:/dev", "serena", "src", "interprompt")))
r.add(OtherRepo("reframer", "reframer", os.path.join("..", "reframer", "reframer", "interprompt")))
r.runMain()
