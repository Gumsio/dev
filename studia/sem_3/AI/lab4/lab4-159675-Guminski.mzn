

% decision variables
array[Classes, Groups] of var Slots: dec_slot;
array[Classes, Groups] of var Teachers: dec_teacher;
array[Classes, Groups] of var Rooms: dec_room; 

% teacher can teach class
constraint
  forall(c in Classes, g in Groups) (
    dec_teacher[c,g] in { t | t in Teachers where c in CanTeach[t] }
  );

% class can be executed in a class
constraint
  forall(c in Classes, g in Groups) (
    dec_room[c,g] in Suitable[c]
  );

% no teacher bilocation
constraint
  forall(t in Teachers, s in Slots) (
    sum([ bool2int(dec_teacher[c,g] == t /\ dec_slot[c,g] == s)
          | c in Classes, g in Groups ]) <= 1
  );

% no student group bilocation
constraint
  forall(g in Groups, s in Slots) (
    sum([ bool2int(dec_slot[c,g] == s) | c in Classes ]) <= 1
  );

% one group - one room
constraint
  forall(r in Rooms, s in Slots) (
    sum([ bool2int(dec_room[c,g] == r /\ dec_slot[c,g] == s)
          | c in Classes, g in Groups ]) <= 1
  );

solve satisfy;

output [
  concat([ show(fix(dec_slot[c,g])), " ", show(g), " ", show(c), " ", show(fix(dec_teacher[c,g])), " ", show(fix(dec_room[c,g])), "\n" ])
  | s in Slots, g in Groups, c in Classes where fix(dec_slot[c,g]) == s
];
