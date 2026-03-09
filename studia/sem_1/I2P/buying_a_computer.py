n = int(input())
models = {}
for model_count in range(n):
    name, cpu, gpu, disc, ram, price = input().split()
    model = {'cpu':int(cpu), 'gpu':int(gpu), 'disc':int(disc), 'ram':int(ram), 'price': int(price)}
    models[name] = model
m = int(input())
for customer_counter in range(m):
    req_list = input().split()
    poss_comps = list(models.keys())
    for req in req_list:
        spec, value = req.split(':')
        for model in models:
            if models[model][spec] < int(value) and model in poss_comps: poss_comps.remove(model)
    cheapest_comps = [poss_comps[0]]
    for comp in poss_comps:
        if models[comp]['price'] == models[cheapest_comps[0]]['price']:
            cheapest_comps.append(comp)
        elif models[comp]['price'] < models[cheapest_comps[0]]['price']:
            cheapest_comps = []
            cheapest_comps.append(comp)
    cheapest_comps.sort()
    print(cheapest_comps[0])