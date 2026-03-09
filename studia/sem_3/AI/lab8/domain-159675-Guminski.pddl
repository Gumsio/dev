(define
	(domain world-of-blocks)
	(:requirements :adl)
	(:predicates
		(on-top ?x ?y)
		(on-floor ?x)
		(clear ?x)
		(is_held ?x)
		(free-arm)
	)
	; pick up the block ?x from the floor
	(:action pickup-from-floor
	    :parameters (?x)
	    :precondition
	    (and
	        (clear ?x)
	        (on-floor ?x)
	        (free-arm)
	    )
	    :effect
	    (and
	        (not (on-floor ?x))
	        (is_held ?x)
	        (not (free-arm))
	    )
	)
	; pick up the block ?x from the block ?y
	(:action pickup-from-block
	    :parameters (?x ?y)
	    :precondition
	    (and
	        (not (= ?x ?y))
	        (clear ?x)
	        (on-top ?x ?y)
	        (free-arm)
	    )
	    :effect
	    (and
	        (not (on-top ?x ?y))
	        (clear ?y)
	        (is_held ?x)
	        (not (free-arm))
	    )
	)
	; put down the block ?x on floor
	(:action putdown-to-floor
	    :parameters (?x)
	    :precondition
	    (and
	        (is_held ?x)
	        (not (free-arm))
	    )
	    :effect
	    (and
	        (not (is_held ?x))
	        (on-floor ?x)
	        (clear ?x)
	        (free-arm)
	    )
	)
	; put down the block ?x on the block ?y
	(:action putdown-to-block
	    :parameters (?y ?x)
	    :precondition
	    (and
	        (not (= ?x ?y))
	        (is_held ?x)
	        (not (free-arm))
	        (clear ?y)
	    )
	    :effect
	    (and
	        (not (is_held ?x))
	        (free-arm)
	        (on-top ?x ?y)
	        (not (clear ?y))
	        (clear ?x)
	    )
	)
)