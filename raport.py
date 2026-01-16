nilai = {
    'asep' : {
      'Bahasa Inggris' : 80 ,
      'Matematika' : 85 ,
      'fisika' : 70 ,


    },
    
    'abdul' : {
      'Bahasa Inggris' : 95 ,
      'Matematika' : 70 ,
      'fisika' : 60 

    },

    'bunga' : {
       'Bahasa Inggris' : 90 ,
       'Matematika' : 85 ,    
       'fisika' : 95 
    }
    
} 

nama = input ('Masukkan nama anda : ').lower()
if nama in nilai :
    print ('Nilai anda')
    for raport , skor in nilai[nama].items():
        print (f"{raport} : {skor}") 
    total = sum(nilai[nama].values())
    print (f'total nilai : {total}')
    rata_nilai = int(total / len(nilai[nama].values()))
    print (f'nilai rata-rata : {rata_nilai}')

    if rata_nilai >= 75 : 
      print ('Selamat anda lulus')

    else :
      print ('maaf anda tidak lulus')
   
   



else : 
  print ('Error! nama tidak ditemukan')


 