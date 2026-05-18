:- discontiguous male/1.
:- discontiguous female/1.
% SECTION 1 – FACTS  (raw family data)
% gender/1 – each person's gender
male(juma).      % Grandparent (paternal)
female(josephine).      % Grandparent(paternal)
male(shikuku).       % Grandparent (maternal)
female(paskalia).     % Grandparent (maternal)

male(joseph).        % Parent (child of juma & josephine)
male(benson).        % Parent (child of juma & josephine)
female(foska).     % Parent (child of juma & josephine)
male(monday).       % Parent (child of shikuku & paskalia)
female(agnes).     % Parent (married into family – spouse of benson)

male(timothy).         % Child of benson & agnes
female(emilly).     % Child of benson & agnes
male(edward).       % Child of foska & monday    (cousin of timothy/emilly)
female(hellen).       % Child of foska & monday    (cousin of timothy/emilly)

male(dennis).      % Grandchild of benson & agnes(child of timothy)
female(witney).     % Grandchild of benson & agnes(child of timothy)


% parent/2 – parent(Parent, Child)
parent(juma, joseph).
parent(juma, benson).
parent(juma, foska).
parent(josephine, joseph).
parent(josephine, benson).
parent(josephine, foska).

parent(shikuku, monday).
parent(shikuku, agnes).
parent(paskalia, monday).
parent(paskalia, agnes).

parent(benson,timothy).
parent(benson, emilly).
parent(agnes,timothy).
parent(agnes,emilly).

parent(foska, edward).
parent(foska, hellen).
parent(monday, edward).
parent(monday,hellen).

parent(timothy,dennis).
parent(timothy,witney).

% SECTION 2 – RULES

% grandparent/2 – X is a grandparent of Z if X is a parent of Y and Y is a parent of Z
grandparent(X, Z) :-
    parent(X, Y),
    parent(Y, Z).

% grandchild/2 – X is a grandchild of Z if Z is a grandparent of X
grandchild(X, Z) :-
    grandparent(Z, X).

% sibling/2 – X and Y share a parent, and X is not the same person as Y
sibling(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \= Y.

% brother/2 – X is a brother of Y if they are siblings and X is male
brother(X, Y) :-
    sibling(X, Y),
    male(X).

% sister/2 – X is a sister of Y if they are siblings and X is female
sister(X, Y) :-
    sibling(X, Y),
    female(X).

% uncle/2 – X is an uncle of Y if X is a brother of Y's parent
uncle(X, Y) :-
    parent(P, Y),
    brother(X, P).

% aunt/2 – X is an aunt of Y if X is a sister of Y's parent
aunt(X, Y) :-
    parent(P, Y),
    sister(X, P).