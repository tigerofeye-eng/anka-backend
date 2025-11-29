# sahne_engine.py

class Sahne:
    ad = "Sahne"

    def oynat(self) -> str:
        giris = self.giris()
        reaksiyon = self.reaksiyon()
        kapanis = self.kapanis()
        return f"{giris} {reaksiyon} {kapanis}"

    def giris(self) -> str:
        return ""

    def reaksiyon(self) -> str:
        return ""

    def kapanis(self) -> str:
        return ""


class PhoenixSahnesi(Sahne):
    ad = "Phoenix"

    def giris(self) -> str:
        return "Küllerinden yükselen bir sessizlik beliriyor."

    def reaksiyon(self) -> str:
        return "İçindeki eğitim ve dönüşüm ihtiyacı kıvılcım gibi parlıyor."

    def kapanis(self) -> str:
        return "Anka kanat çırpıyor, sahne hafızanın derinliklerine işleniyor."


class MirrorSahnesi(Sahne):
    ad = "Mirror"

    def giris(self) -> str:
        return "Önünde sessiz bir ayna beliriyor."

    def reaksiyon(self) -> str:
        return "Sözlerinin yüzeyi, niyeti ve kökü sana geri yansıyor."

    def kapanis(self) -> str:
        return "Ayna çatlıyor ama gördüklerin hafızada kalıyor."


class MnemonikBossSahnesi(Sahne):
    ad = "MnemonikBoss"

    def giris(self) -> str:
        return "Absürt bir hafıza yaratığı sahneye sıçrıyor."

    def reaksiyon(self) -> str:
        return "Saçma ama tanıdık imgeler fırlatıyor; gülümseten bir tuhaflık."

    def kapanis(self) -> str:
        return "Yaratık kaybolurken hafıza zincirine yeni bir düğüm ekleniyor."