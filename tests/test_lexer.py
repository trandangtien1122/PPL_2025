from utils import Tokenizer


def test_id_001():
    source = "abc"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_id_002():
    source = "abc_1"
    expected = "abc_1,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_id_003():
    source = "abc_1_ABC"
    expected = "abc_1_ABC,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_id_004():
    source = "_abc_1_ABC"
    expected = "_abc_1_ABC,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_id_005():
    source = "_abc_1_ABC AcA1 aca1"
    expected = "_abc_1_ABC,AcA1,aca1,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_id_006():
    source = "1acs"
    expected = "1,acs,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_id_007():
    source = "acb ACB _acb a_1 AaA WriteLn writeln WRITELN"
    expected = "acb,ACB,_acb,a_1,AaA,WriteLn,writeln,WRITELN,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_comment_008():
    source = """
    /* This is a block comment, that
    may span in many lines  #comment a */
    a #this is a line comment
    """
    expected = "a,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_comment_009():
    source = """
    a #this is a line comment
    #comment a
    b
    #ca!asd.0z.a_@#4%
    """
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_key_word_010():
    """Test keywords recognition"""
    source = "class extends static final if else for do then to downto new this void boolean int float string true false nil break continue return"
    expected = "class,extends,static,final,if,else,for,do,then,to,downto,new,this,void,boolean,int,float,string,true,false,nil,break,continue,return,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_int_011():
    """Test integer literals"""
    source = "42 0 255 2500"
    expected = "42,0,255,2500,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_012():
    """Test float literals"""
    source = "9.0 12e8 1. 0.33E-3 128e+42"
    expected = "9.0,12e8,1.,0.33E-3,128e+42,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_booleanlit_013():
    source = "true false"
    expected = "true,false,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_unclosed_014():
    source = '"Hello World'
    expected = "Unclosed String: Hello World"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_illegal_015():
    source = '"Hello \\x World"'
    expected = "Illegal Escape In String: Hello \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_016():
    source = '"This is a string containing tab \\t \\b"'
    expected = 'This is a string containing tab \\t \\b,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_error_character_017():
    """Test error character (non-ASCII or invalid character)"""
    source = "int x := 5; @ invalid"
    expected = "int,x,:=,5,;,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_018():
    """Test valid string literals with escape sequences"""
    source = '"This is a string containing tab \\t" "He asked me: \\"Where is John?\\""'
    expected = "This is a string containing tab \\t,He asked me: \\\"Where is John?\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_019():
    """Test string literals return content without quotes"""
    source = '"Hello World"'
    expected = "Hello World,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_020():
    """Test empty string literal"""
    source = '""'
    expected = ",EOF"  # Empty string content
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_operators_separators_021():
    """Test operators and separators"""
    source = "+ - * / \\ % == != < <= > >= && || ! := ^ new . ( ) [ ] { } , ; :"
    expected = "+,-,*,/,\\,%,==,!=,<,<=,>,>=,&&,||,!,:=,^,new,.,(,),[,],{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_invalid_float_022():
    source = "143e"
    expected = "143,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_invalid_float_023():
    source = ".12"
    expected = ".,12,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_nested_comment_024():
    source = "/* this is /* nested */ not really */"
    expected = "not,really,*,/,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_array_literal_025():
    source = "{1,23,1241}"
    expected = "{,1,,,23,,,1241,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_unterminated_block_comment_026():
    source = "int x; /* An invalid comment"
    expected = "int,x,;,/,*,An,invalid,comment,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_with_no_decimal_part_027():
    source = "123E-5"
    expected = "123E-5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_all_escape_sequences_in_string_028():
    source = r'"\b\f\r\n\t\"\\"'
    expected = r'\b\f\r\n\t\"\\,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_keywords_as_part_of_identifiers_029():
    source = "classy fortran"
    expected = "classy,fortran,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_mixed_valid_and_error_tokens_030():
    source = 'int x := 5; $ "unclosed'
    expected = "int,x,:=,5,;,Error Token $"
    print(Tokenizer(source).get_tokens_as_string())
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_identifier_starting_with_keyword_substring_031():
    source = r'ifelse new_variable "\n"'
    expected = r"ifelse,new_variable,\n,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_identifier_containing_keyword_substring_032():
    source = "my_string_var main_class"
    expected = "my_string_var,main_class,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_033():
    source = "1.e-3 2. 3E-3"
    expected = "1.e-3,2.,3E-3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_very_long_identifier_034():
    source = "a_very_long_identifier_that_goes_on_and_on_to_test_lexer_limits_12345"
    expected = "a_very_long_identifier_that_goes_on_and_on_to_test_lexer_limits_12345,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_keywords_without_whitespace_035():
    source = "if(true)then{return;}"
    expected = "if,(,true,),then,{,return,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_identifier_with_only_underscores_036():
    source = "_ __ ___"
    expected = "_,__,___,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_large_integer_literal_037():
    source = "98765432109876543210"
    expected = "98765432109876543210,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_integer_followed_by_dot_operator_038():
    source = "123.method"
    expected = "123.,method,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_with_leading_zero_in_decimal_039():
    source = "1.0005"
    expected = "1.0005,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_with_large_exponent_040():
    source = "1.2300e100"
    expected = "1.2300e100,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_just_a_dot_041():
    source = "0."
    expected = "0.,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_ending_with_e_error_042():
    source = "123e"
    expected = "123,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_with_double_dots_error_043():
    source = "12.34.56"
    expected = "12.34,.,56,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_with_escaped_backslash_044():
    source = r'"a\\b"'
    expected = r'a\\b,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_starting_with_escaped_quote_045():
    source = r'"\"hello"'
    expected = r'\"hello,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_ending_with_escaped_backslash_046():
    source = r'"hello\\"'
    expected = r"hello\\,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_containing_operators_047():
    source = r'"+-*/:=^"'
    expected = r'+-*/:=^,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_with_comment_markers_048():
    source = r'"/* not a comment */ # neither is this"'
    expected = r'/* not a comment */ # neither is this,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_unclosed_string_at_eof_049():
    source = '"abc'
    expected = 'Unclosed String: abc'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_with_invalid_escape_char_50():
    source = r'"hello\z"'
    expected = r'Illegal Escape In String: hello\z'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_empty_block_comment_051():
    source = "/**/"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_empty_line_comment_052():
    source = "#\n"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_code_adjacent_to_block_comment_053():
    source = "a/*comment*/b"
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_code_adjacent_to_line_comment_054():
    source = "a#comment\nb"
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_block_comment_with_only_stars_055():
    source = "/**********/"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_unterminated_block_comment_complex_056():
    source = "a := /* start comment \n another line */"
    expected = "a,:=,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_all_two_char_operators_057():
    source = "!= == <= >= || && :="
    expected = "!=,==,<=,>=,||,&&,:=,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_adjacent_operators_058():
    source = "+-*/%^"
    expected = "+,-,*,/,%,^,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_operator_salad_059():
    source = "a[b+c] := {d,e}; ~f() & g"
    expected = "a,[,b,+,c,],:=,{,d,,,e,},;,~,f,(,),&,g,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_division_and_comment_060():
    source = "a / /*b*/ c"
    expected = "a,/,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_ampersand_and_logical_and_061():
    source = "a & b && c"
    expected = "a,&,b,&&,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_invalid_character_in_code_062():
    source = "int price := 5$;"
    expected = "int,price,:=,5,Error Token $"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_unclosed_string_followed_by_code_063():
    source = '"hello \n world'
    expected = 'Unclosed String: hello '
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_multiple_illegal_escapes_064():
    source = r'"\a \b \c"'
    expected = r'Illegal Escape In String: \a'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_with_cr_and_lf_065():
    source = '"line1\r\nline2"'
    expected = 'Unclosed String: line1'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_invalid_operator_sequence_066():
    source = "a = b"
    expected = "a,Error Token ="
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_line_with_all_token_types_067():
    source = 'final int x := 10; # comment\n string s := "hello";'
    expected = "final,int,x,:=,10,;,string,s,:=,hello,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_array_literal_with_mixed_types_lexing_068():
    source = "{1, 2.5, true, \"a\"}"
    expected = "{,1,,,2.5,,,true,,,a,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_and_dot_and_int_069():
    source = "1.2.3"
    expected = "1.2,.,3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_and_dot_and_int_70():
    source = "1.2 2.3"
    expected = "1.2,2.3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_static_final_order_071():
    source = "static final int x; final static int y;"
    expected = "static,final,int,x,;,final,static,int,y,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_complex_expression_lexing_072():
    source = "x > 5 && y <= 10 || !(z == true)"
    expected = "x,>,5,&&,y,<=,10,||,!,(,z,==,true,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_method_call_chain_lexing_073():
    source = "object.method1().method2(arg)"
    expected = "object,.,method1,(,),.,method2,(,arg,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_constructor_and_new_keyword_074():
    source = "MyClass obj:=new MyClass();"
    expected = "MyClass,obj,:=,new,MyClass,(,),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_concatenation_and_other_ops_075():
    source = "a ^ b + c"
    expected = "a,^,b,+,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_downto_keyword_and_identifiers_076():
    source = "for i := 10 downto 1 do"
    expected = "for,i,:=,10,downto,1,do,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_negative_numbers_and_subtraction_077():
    source = "x := -5; y - 5"
    expected = "x,:=,-,5,;,y,-,5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_int_division_operator_078():
    source = r"10 \ 3"
    expected = r"10,\,3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_nil_literal_079():
    source = "object := nil;"
    expected = "object,:=,nil,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_reference_and_destructor_symbols_080():
    source = "int & ref; ~MyClass();"
    expected = "int,&,ref,;,~,MyClass,(,),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_identifier_ending_with_keyword_pattern_081():
    source = "myif"
    expected = "myif,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_file_with_only_comments_082():
    source = "/* block comment */ # line comment\n/**/"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_file_with_only_whitespace_083():
    source = " \t\r\n \t\t \n"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_assign_followed_by_unary_minus_084():
    source = "x := -y"
    expected = "x,:=,-,y,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_block_comment_containing_string_quotes_085():
    source = '/* a := "this is not a string" */'
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_with_mixed_escapes_086():
    source = r'"\t valid \k invalid"'
    expected = r'Illegal Escape In String: \t valid \k'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_boolean_operators_no_space_087():
    source = "a&&b||!c"
    expected = "a,&&,b,||,!,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_starting_with_dot_is_separate_tokens_088():
    source = ".5"
    expected = ".,5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_zero_integer_literal_089():
    source = "0"
    expected = "0,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_float_with_explicit_positive_exponent_090():
    source = "3.14e+10"
    expected = "3.14e+10,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_block_comment_ending_at_eof_091():
    source = "int x; /* final comment */"
    expected = "int,x,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_line_comment_at_eof_without_newline_092():
    source = "a := 1 # no newline here"
    expected = "a,:=,1,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_line_comment_at_eof_without_newline_093():
    source = "a := 1#no newline here"
    expected = "a,:=,1,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_string_with_only_whitespace_094():
    source = '"  \t  "'
    expected = '  \t  ,EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_ambiguous_operator_sequence_095():
    source = "a---b"
    expected = "a,-,-,-,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_ambiguous_operator_sequence_96():
    source = "a:=:b"
    expected = "a,:=,:,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_multiple_error_chars_097():
    source = "a @$ b"
    expected = "a,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_unclosed_string_with_error_char_after_098():
    source = '"start\n$'
    expected = 'Unclosed String: start'
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_error_chars_in_comment_099():
    source = "#a @$ b"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_error_chars_in_comment_100():
    source = "/*a @$ b*/"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected