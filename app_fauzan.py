from flask import Flask, render_template, request, redirect, url_for, flash, make_response
import pymysql
from datetime import datetime
from fpdf import FPDF

app_fauzan = Flask(__name__)
app_fauzan.secret_key = "fauzan_rahasia_123"



def hitung_nilai_akhir_fauzan(tugas, uts, uas):
    return (int(tugas) + int(uts) + int(uas)) // 3

def koneksi_database_fauzan():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="", 
        database="rapot_fauzan",
        cursorclass=pymysql.cursors.DictCursor
    )



@app_fauzan.route('/')
def halaman_utama_fauzan():
    f_nama = request.args.get('filter_nama', '')
    f_smt = request.args.get('filter_semester', '')
    f_thn = request.args.get('filter_tahun', '')

    db_fauzan = koneksi_database_fauzan()
    with db_fauzan.cursor() as kursor_fauzan:
        kursor_fauzan.execute("SELECT DISTINCT nama FROM siswa_fauzan")
        list_siswa = kursor_fauzan.fetchall()
        kursor_fauzan.execute("SELECT DISTINCT semester FROM nilai_fauzan")
        list_semester = kursor_fauzan.fetchall()
        kursor_fauzan.execute("SELECT DISTINCT tahun_ajaran FROM nilai_fauzan")
        list_tahun = kursor_fauzan.fetchall()

        sql_fauzan = """
            SELECT n.*, s.nama, m.nama_mapel 
            FROM nilai_fauzan n
            JOIN siswa_fauzan s ON n.nis = s.nis
            JOIN mapel_fauzan m ON n.id_mapel = m.id_mapel
            WHERE 1=1
        """
        params = []
        if f_nama:
            sql_fauzan += " AND s.nama = %s"
            params.append(f_nama)
        if f_smt:
            sql_fauzan += " AND n.semester = %s"
            params.append(f_smt)
        if f_thn:
            sql_fauzan += " AND n.tahun_ajaran = %s"
            params.append(f_thn)

        
        sql_fauzan += " ORDER BY n.id_nilai ASC"

        kursor_fauzan.execute(sql_fauzan, tuple(params))
        data_fauzan = kursor_fauzan.fetchall()
        
    db_fauzan.close()
    return render_template('index_fauzan.html', 
                           daftar_nilai_fauzan=data_fauzan,
                           list_siswa=list_siswa,
                           list_semester=list_semester,
                           list_tahun=list_tahun,
                           sel_nama=f_nama,
                           sel_smt=f_smt,
                           sel_thn=f_thn)



@app_fauzan.route('/unduh_pdf_fauzan')
def unduh_pdf_fauzan():
    nama_cari = request.args.get('nama', '')
    smt_val = request.args.get('semester', '')
    tahun_cari = request.args.get('tahun', '')
    
    db_fauzan = koneksi_database_fauzan()
    with db_fauzan.cursor() as kursor_fauzan:
        sql_fauzan = """
            SELECT s.nama, m.nama_mapel, n.nilai_tugas, n.nilai_uts, n.nilai_uas, 
                   n.nilai_akhir, n.deskripsi, n.semester, n.tahun_ajaran
            FROM nilai_fauzan n
            JOIN siswa_fauzan s ON n.nis = s.nis
            JOIN mapel_fauzan m ON n.id_mapel = m.id_mapel
            WHERE 1=1
        """
        params = []
        if nama_cari:
            sql_fauzan += " AND s.nama = %s"
            params.append(nama_cari)
        if smt_val:
            sql_fauzan += " AND n.semester = %s"
            params.append(smt_val)
        if tahun_cari:
            sql_fauzan += " AND n.tahun_ajaran = %s"
            params.append(tahun_cari)
        
        sql_fauzan += " ORDER BY s.nama ASC, n.tahun_ajaran DESC, n.semester ASC"
        kursor_fauzan.execute(sql_fauzan, tuple(params))
        data_fauzan = kursor_fauzan.fetchall()
    db_fauzan.close()

    if not data_fauzan:
        return "Data tidak ditemukan.", 404

    pdf = FPDF()
    grup_terakhir = None 

    for i, d in enumerate(data_fauzan):
        grup_sekarang = f"{d['nama']}_{d['semester']}_{d['tahun_ajaran']}"

        if grup_sekarang != grup_terakhir:
            pdf.add_page()
            grup_terakhir = grup_sekarang
            
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(0, 10, "LAPORAN HASIL BELAJAR SISWA (RAPOT)", 0, 1, 'C')
            pdf.set_font("Arial", '', 11)
            pdf.cell(0, 7, "SMK NEGERI 2 CIMAHI", 0, 1, 'C')
            pdf.ln(5)
            
            pdf.set_font("Arial", 'B', 10)
            pdf.cell(30, 8, "Nama Siswa", 0, 0); pdf.cell(0, 8, f": {d['nama']}", 0, 1)
            label_smt = "1 (GANJIL)" if str(d['semester']) == '1' else "2 (GENAP)"
            pdf.cell(30, 8, "Semester", 0, 0); pdf.cell(0, 8, f": {label_smt}", 0, 1)
            pdf.cell(30, 8, "Tahun Ajaran", 0, 0); pdf.cell(0, 8, f": {d['tahun_ajaran']}", 0, 1)
            pdf.ln(2)

            pdf.set_fill_color(230, 230, 230)
            pdf.set_font("Arial", 'B', 9)
            pdf.cell(10, 10, 'No', 1, 0, 'C', True)
            pdf.cell(50, 10, 'Mata Pelajaran', 1, 0, 'C', True)
            pdf.cell(12, 10, 'Tgs', 1, 0, 'C', True)
            pdf.cell(12, 10, 'UTS', 1, 0, 'C', True)
            pdf.cell(12, 10, 'UAS', 1, 0, 'C', True)
            pdf.cell(15, 10, 'Akhir', 1, 0, 'C', True)
            pdf.cell(55, 10, 'Deskripsi Kemajuan Belajar', 1, 1, 'C', True)

        pdf.set_font("Arial", '', 9)
        pdf.cell(10, 10, str(i+1), 1, 0, 'C') 
        pdf.cell(50, 10, str(d['nama_mapel']), 1)
        pdf.cell(12, 10, str(d['nilai_tugas']), 1, 0, 'C')
        pdf.cell(12, 10, str(d['nilai_uts']), 1, 0, 'C')
        pdf.cell(12, 10, str(d['nilai_uas']), 1, 0, 'C')
        pdf.set_font("Arial", 'B', 9)
        pdf.cell(15, 10, str(d['nilai_akhir']), 1, 0, 'C')
        
        pdf.set_font("Arial", 'I', 8)
        pdf.cell(55, 10, str(d['deskripsi']), 1)
        pdf.ln(10)
        
        is_akhir_grup = False
        if i + 1 < len(data_fauzan):
            next_d = data_fauzan[i+1]
            if f"{next_d['nama']}_{next_d['semester']}_{next_d['tahun_ajaran']}" != grup_sekarang:
                is_akhir_grup = True
        else:
            is_akhir_grup = True

        if is_akhir_grup:
            pdf.ln(10)
            pdf.set_font("Arial", '', 9)
            pdf.cell(130, 5, "", 0, 0)
            pdf.cell(60, 5, f"Cimahi, {datetime.now().strftime('%d %B %Y')}", 0, 1, 'C')
            pdf.cell(60, 5, "Orang Tua/Wali,", 0, 0, 'C')
            pdf.cell(70, 5, "", 0, 0)
            pdf.cell(60, 5, "Wali Kelas,", 0, 1, 'C')
            pdf.ln(15)
            pdf.cell(60, 5, "( ............................... )", 0, 0, 'C')
            pdf.cell(70, 5, "", 0, 0)
            pdf.cell(60, 5, "( Kiki Juniantie, S.Pd. )", 0, 1, 'C')

    pdf_output = pdf.output(dest='S')
    response = make_response(bytes(pdf_output) if not isinstance(pdf_output, str) else pdf_output.encode('latin-1'))
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = "inline; filename=Rapot_Fauzan.pdf"
    return response


@app_fauzan.route('/tambah_nilai_fauzan', methods=['GET', 'POST'])
def tambah_nilai_fauzan():
    db_fauzan = koneksi_database_fauzan()
    if request.method == 'POST':
        nis, id_mapel = request.form['nis'], request.form['id_mapel']
        n_tugas, n_uts, n_uas = request.form['nilai_tugas'], request.form['nilai_uts'], request.form['nilai_uas']
        deskripsi, semester, tahun = request.form['deskripsi'], request.form['semester'], request.form['tahun_ajaran']
        n_akhir = hitung_nilai_akhir_fauzan(n_tugas, n_uts, n_uas)
        
        with db_fauzan.cursor() as kursor_fauzan:
           
            kursor_fauzan.execute("SELECT id_nilai FROM nilai_fauzan ORDER BY id_nilai DESC LIMIT 1")
            last = kursor_fauzan.fetchone()
            
            if last:
                
                angka_baru = int(last['id_nilai'][1:]) + 1
                id_baru = "N" + str(angka_baru).zfill(3)
            else:
                
                id_baru = "N001"

            kursor_fauzan.execute("INSERT INTO nilai_fauzan VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                                 (id_baru, nis, id_mapel, n_tugas, n_uts, n_uas, n_akhir, deskripsi, semester, tahun))
        db_fauzan.commit()
        db_fauzan.close()
        flash(f"Data Berhasil Ditambah dengan ID: {id_baru}", "success")
        return redirect(url_for('halaman_utama_fauzan'))
    
    with db_fauzan.cursor() as kursor_fauzan:
        kursor_fauzan.execute("SELECT nis, nama FROM siswa_fauzan")
        siswa = kursor_fauzan.fetchall()
        kursor_fauzan.execute("SELECT id_mapel, nama_mapel FROM mapel_fauzan")
        mapel = kursor_fauzan.fetchall()
    db_fauzan.close()
    return render_template('tambah_nilai_fauzan.html', siswa=siswa, mapel=mapel)


@app_fauzan.route('/ubah_nilai_fauzan/<id_nilai>', methods=['GET', 'POST'])
def ubah_nilai_fauzan(id_nilai):
    db_fauzan = koneksi_database_fauzan()
    if request.method == 'POST':
        n_tugas, n_uts, n_uas = request.form['nilai_tugas'], request.form['nilai_uts'], request.form['nilai_uas']
        deskripsi = request.form['deskripsi']
        n_akhir = hitung_nilai_akhir_fauzan(n_tugas, n_uts, n_uas)
        
        with db_fauzan.cursor() as kursor_fauzan:
            kursor_fauzan.execute("UPDATE nilai_fauzan SET nilai_tugas=%s, nilai_uts=%s, nilai_uas=%s, nilai_akhir=%s, deskripsi=%s WHERE id_nilai=%s",
                                 (n_tugas, n_uts, n_uas, n_akhir, deskripsi, id_nilai))
        db_fauzan.commit()
        db_fauzan.close()
        flash(f"Data {id_nilai} berhasil diperbarui!", "success")
        return redirect(url_for('halaman_utama_fauzan'))
    
    with db_fauzan.cursor() as kursor_fauzan:
        kursor_fauzan.execute("SELECT * FROM nilai_fauzan WHERE id_nilai=%s", (id_nilai,))
        data_lama = kursor_fauzan.fetchone()
    db_fauzan.close()
    return render_template('ubah_nilai_fauzan.html', n=data_lama)

@app_fauzan.route('/hapus_nilai_fauzan/<id_nilai>')
def hapus_nilai_fauzan(id_nilai):
    db_fauzan = koneksi_database_fauzan()
    with db_fauzan.cursor() as kursor_fauzan:
        kursor_fauzan.execute("DELETE FROM nilai_fauzan WHERE id_nilai=%s", (id_nilai,))
    db_fauzan.commit()
    db_fauzan.close()
    flash("Data berhasil dihapus!", "success")
    return redirect(url_for('halaman_utama_fauzan'))

if __name__ == '__main__':
    app_fauzan.run(debug=True)