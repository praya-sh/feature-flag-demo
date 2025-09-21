from featureflags import FeatureFlags

flags = FeatureFlags.from_json("featureflags.json")

# logic controlled by flags
def func1():
    if flags.is_enabled("flag1"):
        print("flag1 enabled section")
    else:
        print("flag1 disabled section")

def func2():
    if flags.is_enabled("flag2"):
        print("flag2 enabled section")
    else:
        print("flag2 disabled section")



if __name__ == "__main__":
    func1()
    func2()
