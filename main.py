from pyscript import display

display({
    'Name': 'Band Club',
    'Description': 'A club for playing music of all skill levels.',
    'Meeting Time': 'Every Wednesday 3:30–5:00 PM',
    'Location': 'Room 509'
}, target='output')

display("Band Club meets in Room 509.", target='output')

keys = ['Name', 'Description', 'Meeting Time']
values = ['Dance Club', 'A group that performs and learns dance routines.', 'Every Tuesday 2:00–4:30 PM - Mr. Marutani']
club2 = dict(zip(keys, values))

display(club2, target='output')

club3 = {
    'Name': 'Science Club',
    'Description': 'A club for students who love scientific exploration.',
    'Meeting Time': 'Every Thursday 2:00–3:30 PM',
    'Location': 'Laboratory 201',
    'Advisor': 'Mr. Alalano'
}

club3['Members'] = '25'
club3['Advisor'] = 'Mr. Santos'
del club3['Location']

display(club3, target='output')

display(club3 | club2, target='output')
