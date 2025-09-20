"""
AST Generation module for OPLang programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.OPLangVisitor import OPLangVisitor
from build.OPLangParser import OPLangParser
from src.utils.nodes import *


class ASTGeneration(OPLangVisitor):
    def visitProgram(self, ctx: OPLangParser.ProgramContext):
        return Program(self.visit(ctx.class_list()))

    def visitClass_list(self, ctx: OPLangParser.Class_listContext):
        if ctx.class_list():
            return [self.visit(ctx.class_decl())] + self.visit(ctx.class_list())
        return [self.visit(ctx.class_decl())]

    def visitClass_decl(self, ctx: OPLangParser.Class_declContext):
        return ClassDecl(ctx.ID().getText(), self.visit(ctx.extend()), self.visit(ctx.member_list()))

    def visitExtend(self, ctx: OPLangParser.ExtendContext):
        return ctx.ID().getText() if ctx.ID() else None

    def visitMember_list(self, ctx:OPLangParser.Member_listContext):
        first_member = self.visit(ctx.member())
        if ctx.getChildCount() == 0:
            return []
        elif ctx.member_list():
            return [first_member] + self.visit(ctx.member_list())
        return [first_member]

    def visitMember(self, ctx:OPLangParser.MemberContext):
        return self.visit(ctx.attri_decl())

    def visitAttri_decl(self, ctx:OPLangParser.Attri_declContext):
        is_static, is_final = self.visit(ctx.attri_kind())
        attri_type = self.visit(ctx.type_spec())
        return AttributeDecl(is_static, is_final, attri_type, self.visit(ctx.attri_name_list()))

    def visitType_spec(self, ctx:OPLangParser.Type_specContext):
        if ctx.prim_type():
            return self.visit(ctx.prim_type())
        elif ctx.ID():
            return ClassType(ctx.ID().getText())
        elif ctx.array_type():
            pass #TODO for array type

    def visitPrim_type(self, ctx:OPLangParser.Prim_typeContext):
        if ctx.INT():
            return PrimitiveType('int')
        elif ctx.FLOAT():
            return PrimitiveType('float')
        elif ctx.STRING():
            return PrimitiveType('string')
        return PrimitiveType('boolean')

    def visitAttri_name_list(self, ctx:OPLangParser.Attri_name_listContext):
        return [self.visit(ctx.attri_name())] + self.visit(ctx.attri_name_list()) if ctx.attri_name_list() else [self.visit(ctx.attri_name())]

    def visitAttri_kind(self, ctx:OPLangParser.Attri_kindContext):
        is_static = True if ctx.STATIC() else False
        is_final = True if ctx.FINAL() else False
        return is_static, is_final

    def visitAttri_name(self, ctx:OPLangParser.Attri_nameContext):
        return Attribute(ctx.ID().getText(), self.visit(ctx.init_value()))

    def visitInit_value(self, ctx:OPLangParser.Init_valueContext):
        return self.visit(ctx.exp()) if ctx.exp() else None

    def visitExp(self, ctx:OPLangParser.ExpContext):
        # return [self.visit(ctx.exp())] + [self.visit(ctx.exp1())]
        # TODO for others
        return 1

    # def visitExp1(self, ctx:OPLangParser.Exp1Context):
    #     pass