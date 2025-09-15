
from __future__ import annotations
from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from . import db
from .models import Tarefa

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        descricao = (request.form.get("descricao") or "").strip()
        if not descricao:
            flash("A descrição da tarefa é obrigatória.", "warning")
            return redirect(url_for("tasks.index"))
        nova = Tarefa(descricao=descricao)
        db.session.add(nova)
        try:
            db.session.commit()
            flash("Tarefa adicionada com sucesso!", "success")
        except IntegrityError:
            db.session.rollback()
            flash("Essa descrição já existe. Use uma descrição única.", "danger")
        return redirect(url_for("tasks.index"))
    tarefas = Tarefa.query.order_by(Tarefa.id.desc()).all()
    return render_template("index.html", tarefas=tarefas)

@tasks_bp.route("/delete/<int:tarefa_id>", methods=["POST"])
def delete(tarefa_id: int):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    db.session.delete(tarefa)
    db.session.commit()
    flash("Tarefa excluída.", "info")
    return redirect(url_for("tasks.index"))

@tasks_bp.route("/edit/<int:tarefa_id>", methods=["GET", "POST"])
def edit(tarefa_id: int):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    if request.method == "POST":
        nova_desc = (request.form.get("descricao") or "").strip()
        if not nova_desc:
            flash("A descrição da tarefa é obrigatória.", "warning")
            return redirect(url_for("tasks.edit", tarefa_id=tarefa_id))
        tarefa.descricao = nova_desc
        try:
            db.session.commit()
            flash("Tarefa atualizada com sucesso!", "success")
            return redirect(url_for("tasks.index"))
        except IntegrityError:
            db.session.rollback()
            flash("Essa descrição já existe. Use uma descrição única.", "danger")
            return redirect(url_for("tasks.edit", tarefa_id=tarefa_id))
    return render_template("edit.html", tarefa=tarefa)
