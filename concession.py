#with default arguments when you do def fucntino(rawr,skibidi=0) you can do
# funciton(rawr) and skbidi is by default that thing
# Keyword are just doing funciton(title="MR.") like specificy which thing it means
#*args just the * you can make it accept basically a tuple ()
#**kwargs makes a dictionary so if you do def print(**kwargs) just liek args and do print(street="dkjslf",...) that how
#args and kwargs can be in the same thing jtlyk
#reveresd to reserver a liast reverse(list)
doubles = [x*2 for x in range(1,11)] # you can also add if statement

#match is like if strong and helps replace elif also | is or for match
def day_of_week(day):
    match day:
        case 1:
            return "it is sunday"
        case "stom":
            return "it is tuesday"
        case _: # _ has to be the last
            return "it is monday"


print(day_of_week("Monday"))
print(day_of_week(1))
#{%crsf_token}
#request.POST.get('title')
#movie.save()
# return HttpResponseREdirect('/moives')
#try and except then raise
#JsonResponse