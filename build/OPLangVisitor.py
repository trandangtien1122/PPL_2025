# Generated from D:/Learning/PPL/oplang-compiler/src/grammar/OPLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .OPLangParser import OPLangParser
else:
    from OPLangParser import OPLangParser

# This class defines a complete generic visitor for a parse tree produced by OPLangParser.

class OPLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by OPLangParser#program.
    def visitProgram(self, ctx:OPLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#class_list.
    def visitClass_list(self, ctx:OPLangParser.Class_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#class_decl.
    def visitClass_decl(self, ctx:OPLangParser.Class_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#extend.
    def visitExtend(self, ctx:OPLangParser.ExtendContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#member_list.
    def visitMember_list(self, ctx:OPLangParser.Member_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#member.
    def visitMember(self, ctx:OPLangParser.MemberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#attri_decl.
    def visitAttri_decl(self, ctx:OPLangParser.Attri_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#attri_name_list.
    def visitAttri_name_list(self, ctx:OPLangParser.Attri_name_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#attri_kind.
    def visitAttri_kind(self, ctx:OPLangParser.Attri_kindContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#attri_name.
    def visitAttri_name(self, ctx:OPLangParser.Attri_nameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#init_value.
    def visitInit_value(self, ctx:OPLangParser.Init_valueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#method_decl.
    def visitMethod_decl(self, ctx:OPLangParser.Method_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#static.
    def visitStatic(self, ctx:OPLangParser.StaticContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#method_type.
    def visitMethod_type(self, ctx:OPLangParser.Method_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#constr_decl.
    def visitConstr_decl(self, ctx:OPLangParser.Constr_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#constrc_parms_list.
    def visitConstrc_parms_list(self, ctx:OPLangParser.Constrc_parms_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#des_decl.
    def visitDes_decl(self, ctx:OPLangParser.Des_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#parms_list.
    def visitParms_list(self, ctx:OPLangParser.Parms_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#parms_prime.
    def visitParms_prime(self, ctx:OPLangParser.Parms_primeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#param.
    def visitParam(self, ctx:OPLangParser.ParamContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#param_name_list.
    def visitParam_name_list(self, ctx:OPLangParser.Param_name_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#amp.
    def visitAmp(self, ctx:OPLangParser.AmpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#block_statm.
    def visitBlock_statm(self, ctx:OPLangParser.Block_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#local_decl_list.
    def visitLocal_decl_list(self, ctx:OPLangParser.Local_decl_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#statement_list.
    def visitStatement_list(self, ctx:OPLangParser.Statement_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#local_var_decl.
    def visitLocal_var_decl(self, ctx:OPLangParser.Local_var_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#local_attri_kind.
    def visitLocal_attri_kind(self, ctx:OPLangParser.Local_attri_kindContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#statm.
    def visitStatm(self, ctx:OPLangParser.StatmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#assign_statm.
    def visitAssign_statm(self, ctx:OPLangParser.Assign_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#lhs.
    def visitLhs(self, ctx:OPLangParser.LhsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#if_statm.
    def visitIf_statm(self, ctx:OPLangParser.If_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#else_part.
    def visitElse_part(self, ctx:OPLangParser.Else_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#for_statm.
    def visitFor_statm(self, ctx:OPLangParser.For_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#for_direction.
    def visitFor_direction(self, ctx:OPLangParser.For_directionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#breack_statm.
    def visitBreack_statm(self, ctx:OPLangParser.Breack_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#continue_statm.
    def visitContinue_statm(self, ctx:OPLangParser.Continue_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#return_statm.
    def visitReturn_statm(self, ctx:OPLangParser.Return_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#method_invo_statm.
    def visitMethod_invo_statm(self, ctx:OPLangParser.Method_invo_statmContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#type_spec.
    def visitType_spec(self, ctx:OPLangParser.Type_specContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#prim_type.
    def visitPrim_type(self, ctx:OPLangParser.Prim_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#array_type.
    def visitArray_type(self, ctx:OPLangParser.Array_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#array_type_prim.
    def visitArray_type_prim(self, ctx:OPLangParser.Array_type_primContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#literal.
    def visitLiteral(self, ctx:OPLangParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#array_literal.
    def visitArray_literal(self, ctx:OPLangParser.Array_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#literal_list.
    def visitLiteral_list(self, ctx:OPLangParser.Literal_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#literal_list_tail.
    def visitLiteral_list_tail(self, ctx:OPLangParser.Literal_list_tailContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp.
    def visitExp(self, ctx:OPLangParser.ExpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp1.
    def visitExp1(self, ctx:OPLangParser.Exp1Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp2.
    def visitExp2(self, ctx:OPLangParser.Exp2Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp3.
    def visitExp3(self, ctx:OPLangParser.Exp3Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp4.
    def visitExp4(self, ctx:OPLangParser.Exp4Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp5.
    def visitExp5(self, ctx:OPLangParser.Exp5Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp6.
    def visitExp6(self, ctx:OPLangParser.Exp6Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp7.
    def visitExp7(self, ctx:OPLangParser.Exp7Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp8.
    def visitExp8(self, ctx:OPLangParser.Exp8Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp9.
    def visitExp9(self, ctx:OPLangParser.Exp9Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp_list.
    def visitExp_list(self, ctx:OPLangParser.Exp_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#exp_list_prime.
    def visitExp_list_prime(self, ctx:OPLangParser.Exp_list_primeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#rel_op.
    def visitRel_op(self, ctx:OPLangParser.Rel_opContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#add_sub.
    def visitAdd_sub(self, ctx:OPLangParser.Add_subContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by OPLangParser#mul_div.
    def visitMul_div(self, ctx:OPLangParser.Mul_divContext):
        return self.visitChildren(ctx)



del OPLangParser