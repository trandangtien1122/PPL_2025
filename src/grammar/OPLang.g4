grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text[1:]);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text[1:]);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}

/*
================================================================================
    PARSER
================================================================================
*/

program: class_list EOF; // write for program rule here using vardecl and funcdecl
class_list: class_decl class_list | class_decl;
class_decl: CLASS ID extend LR member_list RR;
extend: EXTENDS ID | ;

member_list: member member_list | ;
member: attri_decl | method_decl | constr_decl | des_decl;

attri_decl: attri_kind type_spec amp attri_name_list SEMI;
attri_name_list: attri_name COMMA attri_name_list | attri_name;
attri_kind: STATIC FINAL | FINAL STATIC | FINAL | STATIC | ;
attri_name: ID init_value;
init_value: ASSIGN exp | ;

method_decl: static method_type amp ID LP parms_list RP block_statm;
static: STATIC | ;
method_type: type_spec | VOID;

constr_decl: ID LP constrc_parms_list RP block_statm;
constrc_parms_list: parms_list | ;
des_decl: TILDE ID LP RP block_statm;

parms_list: parms_prime | ;
parms_prime: param SEMI parms_prime | param;
param: type_spec amp param_name_list;
param_name_list: ID COMMA param_name_list | ID;
amp: AMP | ;

block_statm: LR local_decl_list statement_list RR;
local_decl_list: local_var_decl local_decl_list | ;
statement_list: statm statement_list | ;
local_var_decl: local_attri_kind type_spec amp attri_name_list SEMI;
local_attri_kind: FINAL | ;

// STATEMENT RULES
statm: assign_statm | if_statm | for_statm | breack_statm | continue_statm | return_statm | method_invo_statm | block_statm;
assign_statm: lhs ASSIGN exp SEMI;
lhs: exp6;
if_statm: IF exp THEN statm else_part;
else_part: ELSE statm | ;
for_statm: FOR ID ASSIGN exp for_direction exp DO statm;
for_direction: TO | DOWNTO;
breack_statm: BREAK SEMI;
continue_statm: CONTINUE SEMI;
return_statm: RETURN exp SEMI | RETURN SEMI;
method_invo_statm: exp7 SEMI;

// TYPE RULES
type_spec: prim_type | ID | array_type;
prim_type: FLOAT | INT | STRING | BOOLEAN;
array_type: array_type_prim LB INTLIT RB;
array_type_prim: prim_type | ID;

// LITERAL RULES
literal:
    INTLIT
    | FLOATLIT
    | TRUE
    | FALSE
    | STRINGLIT
    | array_literal
    | NIL
    ;
array_literal: LR literal_list RR;
literal_list: literal literal_list_tail;
literal_list_tail: COMMA literal literal_list_tail | ;

// EXPRESSION RULES
exp: exp OR exp1 | exp1;
exp1: exp1 AND exp2 | exp2;
exp2: exp3 rel_op exp3 | exp3;
exp3: exp3 add_sub exp4 | exp4;
exp4: exp4 mul_div exp5 | exp5;
exp5: exp5 CONCAT exp6 | exp6;
exp6: NOT exp6 | SUB exp6 | ADD exp | exp7;
exp7: exp7 LB exp RB | exp7 DOT ID | exp7 DOT ID LP exp_list RP | exp8;
exp8: NEW ID LP exp_list RP | exp9;
exp9: THIS | ID | literal | LP exp RP;

exp_list: exp_list_prime | ;
exp_list_prime: exp COMMA exp_list_prime | exp;

rel_op: EQUAL | NOT_EQUAL | LESS_THAN | GREATER_THAN | LESS_EQUAL | GREATER_EQUAL;
add_sub: ADD | SUB;
mul_div: MUL | FLOAT_DIV | INT_DIV | MOD;



/*
================================================================================
    LEXER
================================================================================
*/

// Comments
BLOCK_COMMENT: '/*' (. | '\r' | '\n')*? '*/' -> skip;
LINE_COMMENT: '#' ~[\r\n]* -> skip;

// Keywords
BOOLEAN: 'boolean';
BREAK: 'break';
CLASS: 'class';
CONTINUE: 'continue';
DO: 'do';
ELSE: 'else';
EXTENDS: 'extends';
FLOAT: 'float';
IF: 'if';
INT: 'int';
NEW: 'new';
STRING: 'string';
THEN: 'then';
FOR: 'for';
RETURN: 'return';
TRUE: 'true';
FALSE: 'false';
VOID: 'void';
NIL: 'nil';
THIS: 'this';
FINAL: 'final';
STATIC: 'static';
TO: 'to';
DOWNTO: 'downto';

// Operators and Separators
ADD: '+';
SUB: '-';
MUL: '*';
FLOAT_DIV: '/';
INT_DIV: '\\';
MOD: '%';
NOT_EQUAL: '!=';
EQUAL: '==';
LESS_THAN: '<';
GREATER_THAN: '>';
LESS_EQUAL: '<=';
GREATER_EQUAL: '>=';
OR: '||';
AND: '&&';
NOT: '!';
CONCAT: '^';
ASSIGN: ':=';

LB: '[';
RB: ']';
LP: '(';
RP: ')';
LR: '{';
RR: '}';
SEMI: ';';
COLON: ':';
DOT: '.';
COMMA: ',';
TILDE: '~';
AMP: '&';

// Literals
INTLIT: INTF;
FLOATLIT: INTF DEC | INTF DEC? EXP;
STRINGLIT: '"' (VALID_ESCAPE | VALID_SCHAR)* '"' { self.text = self.text[1:-1]; };

ID : LETTER (LETTER | INTF)*;

WS : [ \t\r\n]+ -> skip ; // skip spaces, tabs 

ERROR_CHAR: .;
ILLEGAL_ESCAPE: '"' (VALID_SCHAR | VALID_ESCAPE)* '\\' .;
UNCLOSE_STRING: '"' (VALID_SCHAR | VALID_ESCAPE)*;

/*
================================================================================
    FRAGMENTS
================================================================================
*/

fragment LETTER: [a-zA-Z_];
fragment INTF: [0-9]+;
fragment DEC: '.' INTF?;
fragment EXP: ('e' | 'E') ('-' |'+')? INTF;
fragment VALID_ESCAPE: '\\' [bfnrt"\\];
fragment VALID_SCHAR: ~[\\"\r\n];