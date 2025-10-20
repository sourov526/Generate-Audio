
import os
import time
from openai import OpenAI
from pydub import AudioSegment

# ✅ Make sure you have set your API key:
client = OpenAI(api_key="add here your openai key")

# --- 🎙️ Put your full Japanese documentary text here ---
text_script = """
A Beacon of Knowledge: An In-depth Look at American Universities
The American university system, a vast and multifaceted landscape of higher education, stands as a global leader in innovation, research, and cultural exchange. From the hallowed halls of the Ivy League to the sprawling campuses of public state universities and the specialized focus of liberal arts colleges, the United States offers a diverse array of institutions that attract students and scholars from every corner of the globe. This article delves into the rich history, intricate structure, and dynamic student life that characterize American universities, while also exploring their profound impact on the world and the challenges they face in an ever-evolving society.

The origins of American higher education can be traced back to the colonial era with the founding of Harvard College in 1636. Initially established to train clergy, these early institutions were heavily influenced by the British models of Oxford and Cambridge. The 19th century witnessed a significant transformation with the passage of the Morrill Land-Grant Acts, which led to the establishment of public universities focused on practical subjects like agriculture and engineering, thereby democratizing access to higher education. The German model of the research university, emphasizing academic freedom and scientific inquiry, also took root during this period, shaping the intellectual and innovative spirit that defines many American universities today.

One of the defining features of the American university system is its sheer diversity, offering a unique educational experience for every type of student. At one end of the spectrum are the large public universities, funded by state governments, which offer a wide range of programs and serve a significant portion of the American population, with prominent examples including the University of California system. In contrast, private universities are funded through endowments, tuition, and donations, ranging from major research hubs like Stanford and MIT to smaller, teaching-focused colleges. Within this private sphere exists the prestigious Ivy League, a group of eight historic universities renowned for their academic excellence and influential networks. Differing in focus from these large research institutions are the liberal arts colleges, which concentrate on undergraduate education in the humanities and sciences, fostering critical thinking through small class sizes and close faculty interaction. For students seeking an affordable and accessible pathway to a four-year degree, community colleges offer two-year associate degrees and vocational training. The landscape is further enriched by specialized institutions, such as technical schools, art schools, and military academies, each providing focused training in a specific field.

The path to admission at an American university is known for its comprehensive and holistic nature. Unlike many systems that rely solely on a single metric, U.S. admissions committees consider a variety of factors to build a complete picture of each applicant. While strong academic performance, as evidenced by high school transcripts and GPA, is a primary consideration, it is viewed alongside other components. Standardized tests like the SAT and ACT have historically been a part of this equation, though their importance is evolving. Crucially, applicants are given a voice through personal essays and statements, which allow them to share their unique experiences and aspirations. This qualitative data is supported by letters of recommendation from teachers and counselors who can speak to a student's character and intellectual potential. Furthermore, a deep involvement in extracurricular activities—be it sports, arts, community service, or clubs—demonstrates a well-rounded individual poised to contribute to the campus community.

Life at an American university extends far beyond the classroom, creating a bustling hub of activity with a plethora of opportunities for personal and social growth. A "work hard, play hard" ethos often prevails, where students engage rigorously with their studies while also participating in a wide array of social and recreational activities. This vibrant campus culture is fueled by extensive extracurricular involvement, with an organization for nearly every interest, from student government and debate clubs to a cappella groups and intramural sports. Greek life, consisting of fraternities and sororities, is also a prominent feature of many campuses. This rich tapestry is woven with threads of diversity, as American universities host students from varied backgrounds, fostering an environment of cultural exchange and global perspectives. Tying the community together is the major cultural phenomenon of college sports, particularly football and basketball, which ignite passionate rivalries and unite the student body and alumni in shared spirit.

American universities are at the forefront of research and innovation, driving advancements in science, technology, medicine, and countless other fields. The close collaboration between academia, government, and industry has created a powerful ecosystem for discovery and entrepreneurship. This commitment to research not only attracts top talent from around the world but also contributes significantly to the global knowledge economy. The international reach of American higher education is undeniable, as a large international student body enriches the learning environment and fosters cross-cultural understanding. Furthermore, American universities have a profound impact on educational models and practices worldwide, with many countries adopting similar approaches to curriculum development and research.

Despite their esteemed status, American universities face a number of pressing challenges. The rising cost of tuition and the mounting burden of student debt are significant concerns, raising questions about accessibility and affordability. Issues of diversity, equity, and inclusion remain at the forefront of campus conversations, as institutions strive to create more welcoming and supportive environments for all students. The political climate and debates surrounding free speech and academic freedom also present ongoing complexities. Looking ahead, the landscape of American higher education is poised for further transformation, with the rise of online and hybrid learning models reshaping the delivery of education. There is a growing emphasis on interdisciplinary studies and the development of skills relevant to the 21st-century workforce, and the integration of artificial intelligence is set to revolutionize both teaching and research.

In conclusion, American universities represent a dynamic and influential force in the global landscape of higher education. With a rich history, a diverse range of institutions, a vibrant student life, and a commitment to innovation, they continue to be a beacon of knowledge, attracting the brightest minds and shaping the future of our world. While significant challenges remain, the adaptability and enduring spirit of these institutions suggest that they will continue to evolve and thrive in the years to come.


Sanctuaries of Science and Compassion: An In-depth Look at the Modern Hospital
Hospitals stand as monuments to humanity's enduring quest for health and healing. They are far more than mere buildings; they are complex ecosystems where cutting-edge science, profound compassion, and logistical precision converge. As cornerstones of our communities, hospitals serve as the front lines in the battle against disease, the settings for life's most dramatic beginnings and endings, and the crucibles where medical innovation is forged. This article explores the rich history, intricate structure, and evolving role of hospitals, examining how these vital institutions have transformed from simple shelters for the sick into the high-tech hubs of modern medicine.

The journey of the hospital is a reflection of civilization's own progress. Its ancient roots can be found in the temples of healing in Greece and Egypt, where care was intertwined with religious ritual. During the medieval period, religious orders established hospices that offered charitable care and refuge, focusing more on solace for the soul than on curing the body. The Enlightenment and the Industrial Revolution sparked a profound shift, moving hospitals away from being simple repositories for the poor and terminally ill. Influenced by pioneers like Florence Nightingale, who championed sanitation and professionalized nursing, hospitals began to evolve into organized institutions dedicated to scientific treatment and recovery. The 20th century then unleashed a torrent of medical breakthroughs—the discovery of antibiotics, the refinement of surgical techniques, and the advent of diagnostic imaging—that cemented the hospital's role as the central institution of a rapidly advancing healthcare system.

Today, the landscape of hospitals is remarkably diverse, with institutions tailored to meet a vast array of community and patient needs. They can be categorized by their ownership structure, from public or government-funded hospitals that serve the general populace, to private non-profit institutions that reinvest their earnings into their mission, and for-profit hospitals owned by investors. The scope of care also varies widely. While general hospitals provide comprehensive services for a wide range of common illnesses and injuries, specialized hospitals concentrate their expertise on specific conditions or patient populations, such as dedicated children's hospitals, cancer treatment centers, and psychiatric facilities. Furthermore, hospitals are often classified by the level of care they provide, with a network of primary and secondary care facilities referring the most complex cases to tertiary and quaternary centers, which possess the specialized staff and technology to handle critical and rare conditions. At the apex of this system are teaching hospitals, which are affiliated with universities and uniquely integrate patient care with the vital missions of medical education and pioneering research.

To step inside a modern hospital is to witness a city in miniature, a highly organized system of interdependent parts working around the clock. The most visible components are the clinical departments, each a world unto itself. The high-stakes environment of the Emergency Room serves as the hospital's gateway for acute illness and trauma, while the Intensive Care Unit (ICU) provides constant, life-sustaining monitoring for the most critically ill. Surgical suites are sterile theaters of precision, where teams of surgeons, anesthesiologists, and nurses perform procedures ranging from routine to revolutionary. Other essential departments, such as maternity, pediatrics, oncology, and cardiology, provide specialized care across the human lifespan. This clinical work is performed by a collaborative healthcare team that extends far beyond doctors and nurses to include pharmacists, physical and occupational therapists, laboratory technicians, radiologists, and social workers, all contributing their expertise to the patient's journey. Behind the scenes, a vast network of support services—including administration, IT, sterile processing, housekeeping, and facilities management—forms the invisible backbone that allows for the seamless delivery of care.

The modern hospital is inseparable from the advanced technology that fills its halls. Diagnostic imaging machines like MRI and CT scanners allow physicians to peer inside the human body with incredible detail, while robotic systems such as the da Vinci Surgical System enable surgeons to perform complex procedures with enhanced precision and minimally invasive techniques. The integration of Electronic Health Records (EHRs) has digitized patient information, improving coordination of care and reducing errors, while the rise of telehealth has begun to dissolve the physical walls of the hospital, allowing for remote consultations and monitoring. This relentless wave of innovation ensures that the hospital remains a dynamic environment, constantly evolving to incorporate new tools and treatments that improve patient outcomes.

Ultimately, the purpose of this complex infrastructure is to serve the individual patient. The patient's experience, from the moment of admission through treatment and to a safe discharge, is the central focus. A growing movement towards patient-centered care emphasizes clear communication, empathy, and the active involvement of patients and their families in treatment decisions. This philosophy is supported by rigorous safety protocols and a commitment to upholding patient rights, ensuring that care is not only effective but also respectful and humane. Beyond individual care, hospitals function as essential pillars of their communities. They are often major employers, engines of economic activity, and centers for public health initiatives, offering wellness programs, health screenings, and educational outreach. During public health emergencies, as seen during recent pandemics, hospitals demonstrate their indispensable role as hubs of resilience, expertise, and community leadership.

Despite their critical importance, hospitals today face a formidable array of challenges. Financial pressures are immense, driven by the high cost of technology, pharmaceuticals, and skilled labor, all navigated through a complex web of public and private insurance systems. The dedicated workforce, the very heart of the hospital, is facing unprecedented levels of burnout and staffing shortages. As technology advances, hospitals must also contend with the significant costs of implementation and the persistent threat of cybersecurity risks. Looking to the future, the very model of the hospital is evolving. There is a clear shift from inpatient to outpatient services, a greater reliance on telehealth, and an increased focus on preventative medicine and the management of chronic diseases within the community. The hospital of tomorrow may function less as a standalone destination for the sick and more as the central command hub in a distributed network of care.

In conclusion, the hospital is a testament to human ingenuity and empathy. It has evolved from a place of last resort into a sophisticated center of healing, research, and education. It is an institution where the frontiers of science are pushed daily, yet where the simplest act of kindness can make the most profound difference. While navigating the complex challenges of the 21st century, the hospital remains what it has always been at its core: a sanctuary of hope and a powerful symbol of our collective commitment to preserving and enhancing human life.



"""

# --- Split long text into smaller parts ---
def split_text(text, max_length=2000):
    chunks, current = [], ""
    for line in text.splitlines():
        if len(current) + len(line) > max_length:
            chunks.append(current.strip())
            current = ""
        current += line + "\n"
    if current.strip():
        chunks.append(current.strip())
    return chunks


chunks = split_text(text_script)
print(f"Total chunks to generate: {len(chunks)}")

# --- Ask for desired format ---
valid_formats = ["mp3", "wav", "m4a", "aac", "ogg", "flac"]
chosen_format = input(f"Enter output audio format ({', '.join(valid_formats)}): ").strip().lower()

if chosen_format not in valid_formats:
    print(f"❌ Invalid format. Please choose from: {', '.join(valid_formats)}")
    exit(1)

# --- Generate and save each chunk ---
os.makedirs("output_audio_parts", exist_ok=True)
output_files = []

for i, chunk in enumerate(chunks):
    print(f"🎙️ Generating part {i+1}/{len(chunks)}...")
    speech = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="alloy",
        input=chunk
    )
    mp3_path = f"output_audio_parts/part_{i+1}.mp3"
    with open(mp3_path, "wb") as f:
        f.write(speech.read())

    # Convert MP3 to WAV for safer concatenation
    wav_path = f"output_audio_parts/part_{i+1}.wav"
    segment = AudioSegment.from_file(mp3_path, format="mp3")
    segment.export(wav_path, format="wav")
    output_files.append(wav_path)

# --- Combine all WAV parts ---
print("🎧 Combining all audio parts...")
combined = AudioSegment.empty()
for wav in output_files:
    combined += AudioSegment.from_wav(wav)

# --- Export final file ---
final_filename = f"America.{chosen_format}"

if chosen_format == "m4a":
    combined.export(final_filename, format="mp4", codec="aac", bitrate="192k")
elif chosen_format == "aac":
    combined.export(final_filename, format="adts", codec="aac", bitrate="192k")
else:
    combined.export(final_filename, format=chosen_format)

print(f"✅ Final narration saved as {final_filename}")

