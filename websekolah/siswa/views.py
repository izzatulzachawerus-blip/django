from django.shortcuts import render, redirect
from django.db import connection


# ===================== HELPER =====================

def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def dictfetchone(cursor):
    columns = [col[0] for col in cursor.description]
    row = cursor.fetchone()
    if row is None:
        return None
    return dict(zip(columns, row))


# ===================== LIST =====================

def siswa_list(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT * FROM siswa
            ORDER BY id DESC
        """)
        data_siswa = dictfetchall(cursor)

    return render(request, 'list.html', {
        'keyword': "ngawi musical",
        'data': data_siswa
    })


# ===================== DETAIL =====================

def siswa_detail(request, id):
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM siswa WHERE id = %s",
            [id]
        )
        siswa = dictfetchone(cursor)

    return render(request, 'detail.html', {
        'siswa': siswa,
    })


# ===================== CREATE =====================

def siswa_create(request):
    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip()
        umur = request.POST.get('umur', '').strip()
        tgl_lahir = request.POST.get('tgl_lahir', '').strip()
        status_hadir = request.POST.get('status_hadir')
        nilai_akhir = request.POST.get('nilai_akhir', '').strip()

        # convert umur
        try:
            umur = int(umur) if umur else None
        except ValueError:
            umur = None

        # convert status_hadir ke boolean
        status_hadir = True if status_hadir == 'hadir' else False

        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO siswa (nama, umur, tgl_lahir, status_hadir, nilai_akhir)
                VALUES (%s, %s, %s, %s, %s)
            """, [nama, umur, tgl_lahir, status_hadir, nilai_akhir])

        return redirect('siswa_list')

    return render(request, 'form.html')


# ===================== UPDATE =====================

def siswa_update(request, id):
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM siswa WHERE id = %s",
            [id]
        )
        siswa = dictfetchone(cursor)

    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip()
        umur = request.POST.get('umur', '').strip()
        tgl_lahir = request.POST.get('tgl_lahir', '').strip()
        status_hadir = request.POST.get('status_hadir')
        nilai_akhir = request.POST.get('nilai_akhir', '').strip()

        try:
            umur = int(umur) if umur else None
        except ValueError:
            umur = None

        # convert boolean
        status_hadir = True if status_hadir == 'hadir' else False

        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE siswa
                SET nama=%s, umur=%s, tgl_lahir=%s, status_hadir=%s, nilai_akhir=%s
                WHERE id=%s
            """, [nama, umur, tgl_lahir, status_hadir, nilai_akhir, id])

        return redirect('siswa_list')

    return render(request, 'form_edit.html', {
        'siswa': siswa
    })


# ===================== DELETE =====================

def siswa_delete(request, id):
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM siswa WHERE id = %s",
            [id]
        )
        siswa = dictfetchone(cursor)

    if request.method == 'POST':
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM siswa WHERE id = %s",
                [id]
            )

        return redirect('siswa_list')

    return render(request, 'delete.html', {
        'siswa': siswa
    })